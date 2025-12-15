from typing import Dict, Any, List
import re
from agents.research_agent import ResearchAgent
from agents.analysis_agent import AnalysisAgent
from agents.memory_agent import MemoryAgent
from models.task import Task, TaskType
from utils.logger import AgentLogger

class Coordinator:
    def __init__(self):
        self.research_agent = ResearchAgent()
        self.analysis_agent = AnalysisAgent()
        self.memory_agent = MemoryAgent()
        self.logger = AgentLogger()
        self.task_queue = []
        
    def handle_query(self, query: str) -> str:
        """Main entry point for handling user queries"""
        self.logger.log("Coordinator", "handle_query", {"query": query})
        
        # Step 1: Check memory first (vector similarity search)
        memory_result = self.memory_agent.retrieve(query)
        if memory_result:
            self.logger.log("Coordinator", "memory_hit", {
                "match_type": memory_result["match_type"],
                "score": memory_result["score"]
            })
            # Only return from memory if similarity is high enough
            if memory_result["score"] > 0.6:
                return f"📚 From Memory (similarity: {memory_result['score']:.2f}):\n{memory_result['response']}"
            else:
                self.logger.log("Coordinator", "memory_low_similarity", {
                    "score": memory_result["score"],
                    "action": "proceeding_with_new_research"
                })
        
        # Step 2: Plan tasks based on query analysis
        tasks = self._analyze_query(query)
        self.logger.log("Coordinator", "task_plan", {
            "tasks": [t.type.value for t in tasks],
            "count": len(tasks)
        })
        
        # Step 3: Execute tasks with dependencies
        results = {}
        for task in tasks:
            # Check dependencies
            if not all(dep in results for dep in task.dependencies):
                continue
                
            task_result = self._execute_task(task, query, results)
            if task_result:
                results[task.id] = task_result
                task.result = task_result
        
        # Step 4: Synthesize final response
        final_response = self._synthesize_response(results, query)
        
        # Step 5: Extract topics for memory storage
        topics = self._extract_topics(query, results)
        
        # Step 6: Store in memory (vector storage)
        self.memory_agent.store(
            query=query,
            response=final_response,
            source_agent="coordinator",
            topics=topics,
            confidence=0.9
        )
        
        # Step 7: Add trace information
        trace_info = f"\n\n📝 Agent Coordination Trace:\n"
        trace_info += f"- Total tasks executed: {len(results)}\n"
        trace_info += f"- Memory search performed: Vector similarity\n"
        trace_info += f"- Vector store size: {self.memory_agent.get_vector_stats()['total_documents']} documents\n"
        trace_info += f"- Query topics: {', '.join(topics[:3])}"
        
        return final_response + trace_info
    
    def _analyze_query(self, query: str) -> List[Task]:
        """Analyze query and create task plan"""
        tasks = []
        
        # Check for research needs
        research_keywords = ["what", "find", "research", "information", "tell me", "explain"]
        if any(re.search(rf"\b{kw}\b", query.lower()) for kw in research_keywords):
            research_task = Task(
                id=f"task_{len(tasks)}",
                type=TaskType.RESEARCH,
                description=f"Research information for: {query[:50]}..."
            )
            tasks.append(research_task)
        
        # Check for analysis needs
        analysis_keywords = ["analyze", "compare", "evaluate", "recommend", "which is better", "pros and cons", "trade-offs", "efficiency"]
        if any(re.search(rf"\b{kw}\b", query.lower()) for kw in analysis_keywords):
            analysis_task = Task(
                id=f"task_{len(tasks)}",
                type=TaskType.ANALYSIS,
                description=f"Analyze aspects of: {query[:50]}...",
                dependencies=[tasks[0].id] if tasks else []
            )
            tasks.append(analysis_task)
        
        # If no specific tasks, default to research
        if not tasks:
            tasks.append(Task(
                id="task_0",
                type=TaskType.RESEARCH,
                description=f"General research: {query[:50]}..."
            ))
        
        return tasks
    
    def _execute_task(self, task: Task, original_query: str, previous_results: Dict) -> Any:
        """Execute a single task"""
        self.logger.log("Coordinator", "execute_task", {
            "task_id": task.id,
            "type": task.type.value
        })
        
        if task.type == TaskType.RESEARCH:
            return self.research_agent.research(original_query)
            
        elif task.type == TaskType.ANALYSIS:
            # Get research result for analysis
            research_data = None
            for key, result in previous_results.items():
                if isinstance(result, dict) and "content" in result:
                    research_data = result
                    break
            
            if research_data:
                return self.analysis_agent.analyze(research_data, original_query)
        
        return None
    
    def _synthesize_response(self, results: Dict[str, Any], original_query: str) -> str:
        """Synthesize response from all agent results"""
        response_parts = []
        
        for task_id, result in results.items():
            if "research" in task_id or "task_0" in task_id:
                if isinstance(result, dict) and "content" in result:
                    response_parts.append(f"🔍 Research Findings:\n{result['content']}")
                    
                    # Add confidence if available
                    if "confidence" in result:
                        response_parts[-1] += f"\n(Confidence: {result['confidence']:.2f})"
            
            elif "analysis" in task_id:
                if isinstance(result, dict) and "analysis" in result:
                    response_parts.append(f"📊 Analysis:\n{result['analysis']}")
                    
                    if "recommendation" in result:
                        response_parts[-1] += f"\n\n✅ Recommendation: {result['recommendation']}"
        
        if not response_parts:
            return f"🤖 I've processed your query about '{original_query}' but additional information is needed."
        
        return "\n\n".join(response_parts)
    
    def _extract_topics(self, query: str, results: Dict) -> List[str]:
        """Extract topics from query and results"""
        topics = set()
        
        # Check knowledge_base.py topics first
        from knowledge_base import KNOWLEDGE_BASE
        for key in KNOWLEDGE_BASE:
            if key in query.lower():
                topics.add(key)
        
        # Add from query
        query_lower = query.lower()
        query_topics = ["neural network", "transformer", "cnn", "reinforcement learning", 
                       "machine learning", "deep learning", "ai", "efficiency", "comparison",
                       "papers", "methodologies", "challenges", "trade-offs", "recommend"]
        
        for topic in query_topics:
            if topic in query_lower:
                topics.add(topic)
        
        # Extract from results
        for result in results.values():
            if isinstance(result, dict):
                if "topics" in result:
                    topics.update(result["topics"])
        
        # If no topics found, extract keywords
        if not topics:
            words = re.findall(r'\b[a-z]{4,}\b', query.lower())
            topics.update(words[:3])
        
        return list(topics)[:5]  # Limit to 5 topics
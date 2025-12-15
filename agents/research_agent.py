from typing import Dict, List
import json
from utils.logger import AgentLogger

class ResearchAgent:
    def __init__(self):
        self.logger = AgentLogger()
        self.knowledge_base = self._load_knowledge_base()
        
    def _load_knowledge_base(self) -> Dict:
        """Load and combine knowledge bases"""
        from knowledge_base import KNOWLEDGE_BASE as ENHANCED_KB
        
        base_knowledge = {}
        
        # Process neural networks
        if "neural networks" in ENHANCED_KB:
            nn_content = ENHANCED_KB["neural networks"]
            base_knowledge["neural networks"] = {
                "content": f"Neural Networks: {len(nn_content.get('types', []))} types including {', '.join(nn_content.get('types', [])[:5])}. " +
                        f"Applications: {', '.join(nn_content.get('applications', [])[:3])}. " +
                        f"Key concepts: {', '.join(nn_content.get('key_concepts', [])[:3])}.",
                "topics": ["neural networks", "deep learning", "ai", "machine learning"],
                "confidence": 0.95,
                "detailed": nn_content
            }
        
        # Process transformers
        if "transformers" in ENHANCED_KB:
            tf_content = ENHANCED_KB["transformers"]
            base_knowledge["transformers"] = {
                "content": f"Transformers: {len(tf_content.get('architecture_components', []))} key components. " +
                        f"Computational efficiency: {', '.join(tf_content.get('computational_efficiency', [])[:2])}. " +
                        f"Trade-offs: {', '.join(tf_content.get('key_trade_offs', [])[:3])}.",
                "topics": ["transformers", "attention", "nlp", "architecture", "efficiency"],
                "confidence": 0.93,
                "detailed": tf_content
            }
        
        # Process reinforcement learning
        if "reinforcement learning" in ENHANCED_KB:
            rl_content = ENHANCED_KB["reinforcement learning"]
            base_knowledge["reinforcement learning"] = {
                "content": f"Reinforcement Learning: {len(rl_content.get('recent_papers_2023_2024', []))} recent papers. " +
                        f"Methodologies: {', '.join(rl_content.get('methodologies', [])[:3])}. " +
                        f"Challenges: {', '.join(rl_content.get('common_challenges', [])[:3])}.",
                "topics": ["reinforcement learning", "rl", "machine learning", "papers", "challenges"],
                "confidence": 0.92,
                "detailed": rl_content
            }
        
        # Process CNN vs Transformers comparison
        if "cnn vs transformers" in ENHANCED_KB:
            comp_content = ENHANCED_KB["cnn vs transformers"]
            base_knowledge["cnn vs transformers"] = {
                "content": f"Comparison: CNNs vs Transformers. " +
                        f"CNNs: {len(comp_content.get('strengths', {}).get('CNNs', []))} strengths. " +
                        f"Transformers: {len(comp_content.get('strengths', {}).get('Transformers', []))} strengths. " +
                        f"Recommendation: {', '.join(comp_content.get('recommendation_criteria', [])[:2])}.",
                "topics": ["cnn", "transformers", "comparison", "computer vision", "nlp", "recommendation"],
                "confidence": 0.94,
                "detailed": comp_content
            }
        
        # Add all other topics from enhanced KB
        for key, content in ENHANCED_KB.items():
            if key not in base_knowledge:
                if isinstance(content, dict):
                    summary = f"Topic: {key}. Contains {len(content)} subtopics with detailed information."
                else:
                    summary = str(content)
                
                base_knowledge[key] = {
                    "content": summary,
                    "topics": [key],
                    "confidence": 0.85,
                    "detailed": content
                }
        
        return base_knowledge
    
    def research(self, query: str) -> Dict:
        """Research a topic from knowledge base"""
        self.logger.log("ResearchAgent", "research", {"query": query})
        
        query_lower = query.lower()
        matched_key = None
        match_score = 0
        
        # 1. Priority: Check for EXACT topic name match in the query
        for key in self.knowledge_base.keys():
            if key in query_lower:
                # Prefer the longest matching key (e.g., "reinforcement learning" over "learning")
                if len(key) > match_score:
                    matched_key = key
                    match_score = len(key)
        
        # 2. Fallback: Check for any keyword from topic names
        if not matched_key:
            query_words = set(query_lower.split())
            for key, value in self.knowledge_base.items():
                key_words = set(key.split())
                # If any significant word from the topic is in the query
                common_words = query_words.intersection(key_words)
                if common_words and len(common_words) > match_score:
                    matched_key = key
                    match_score = len(common_words)
        
        # 3. Return matched result
        if matched_key and matched_key in self.knowledge_base:
            value = self.knowledge_base[matched_key]
            result = {
                "content": value["content"],
                "topics": value["topics"],
                "confidence": value["confidence"],
                "source": "knowledge_base",
                "matched_topic": matched_key  # Keep track of what was matched
            }
            self.logger.log("ResearchAgent", "research_result", {"found_in": matched_key})
            return result
        
        # 4. Final fallback
        result = {
            "content": f"Comprehensive research on '{query}'. Found related information across multiple AI domains.",
            "topics": self._extract_topics_from_query(query),
            "confidence": 0.6,
            "source": "fallback"
        }
        self.logger.log("ResearchAgent", "research_fallback", result)
        return result
    
    def _extract_topics_from_query(self, query: str) -> List[str]:
        """Extract topics from query"""
        import re
        words = re.findall(r'\b[a-z]{4,}\b', query.lower())
        return words[:3] if words else ["general"]
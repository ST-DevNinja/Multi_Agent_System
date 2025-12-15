from typing import Dict, List, Any, Optional
import uuid
from datetime import datetime
from models.memory_record import MemoryRecord
from utils.vector_store import VectorStore
from utils.logger import AgentLogger

class MemoryAgent:
    def __init__(self):
        self.logger = AgentLogger()
        self.vector_store = VectorStore()
        self.conversation_history = []
        
    def store(self, query: str, response: str, 
              source_agent: str, topics: List[str],
              confidence: float = 0.8) -> str:
        """Store a memory record"""
        # Create text for vector storage
        memory_text = f"Query: {query}\nResponse: {response}\nTopics: {', '.join(topics)}"
        
        # Create metadata
        metadata = {
            "query": query,
            "response": response,
            "topics": topics,
            "source_agent": source_agent,
            "confidence": confidence,
            "timestamp": datetime.now().isoformat(),
            "type": "memory_record"
        }
        
        # Store in vector database
        doc_id = self.vector_store.store(memory_text, metadata)
        
        # Also store in conversation history
        record = MemoryRecord(
            id=str(uuid.uuid4()),
            query=query,
            response=response,
            topics=topics,
            timestamp=datetime.now(),
            source_agent=source_agent,
            confidence=confidence,
            metadata={"vector_id": doc_id}
        )
        
        self.conversation_history.append(record.to_dict())
        
        self.logger.log("MemoryAgent", "store_memory", {
            "query": query,
            "topics": topics,
            "vector_id": doc_id,
            "record_id": record.id
        })
        
        return record.id
    
    def retrieve(self, query: str, search_type: str = "vector") -> Optional[Dict]:
        """Retrieve memory based on query"""
        self.logger.log("MemoryAgent", "retrieve", {"query": query, "search_type": search_type})
        
        if search_type == "vector":
            # Vector similarity search
            results = self.vector_store.search(query, k=2)
            
            if results["documents"]:
                best_match = results["documents"][0][0]
                metadata = results["metadatas"][0][0]
                distance = results["distances"][0]
                
                # Calculate similarity score (inverse of distance)
                similarity = 1.0 / (1.0 + distance) if distance > 0 else 1.0
                
                # INCREASED THRESHOLD from 0.3 to 0.6
                if similarity > 0.5:  # Changed threshold
                    memory = {
                        "response": metadata.get("response", "No response"),
                        "metadata": metadata,
                        "match_type": "vector_similarity",
                        "score": similarity,
                        "distance": distance
                    }
                    self.logger.log("MemoryAgent", "retrieve_vector_success", memory)
                    return memory
                else:
                    self.logger.log("MemoryAgent", "vector_low_similarity", {
                        "similarity": similarity, 
                        "threshold": 0.6,
                        "reason": "Similarity too low for vector match"
                    })
        
        # Fallback: keyword search
        for record in reversed(self.conversation_history):
            if any(topic in query.lower() for topic in record.get("topics", [])):
                memory = {
                    "response": record["response"],
                    "metadata": record,
                    "match_type": "keyword",
                    "score": 0.7
                }
                self.logger.log("MemoryAgent", "retrieve_keyword", memory)
                return memory
        
        self.logger.log("MemoryAgent", "retrieve_failed", {"query": query})
        return None
    
    def get_conversation_history(self) -> List[Dict]:
        """Get full conversation history"""
        return self.conversation_history
    
    def get_vector_stats(self) -> Dict:
        """Get vector store statistics"""
        return {
            "total_documents": len(self.vector_store.documents),
            "index_size": self.vector_store.index.ntotal if hasattr(self.vector_store.index, 'ntotal') else 0,
            "dimension": self.vector_store.dimension
        }
    
    def clear_vector_store(self):
        """Clear all vector store data"""
        self.vector_store.documents = []
        self.vector_store.metadata = []
        self.vector_store.index.reset()
        self.conversation_history = []
        self.logger.log("MemoryAgent", "clear_store", {"status": "cleared"})
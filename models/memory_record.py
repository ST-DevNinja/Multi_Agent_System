from datetime import datetime
from typing import Dict, List, Any, Optional
from pydantic import BaseModel, Field
import uuid

class MemoryRecord(BaseModel):
    """Structured memory record with metadata"""
    
    # Required fields
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    query: str
    response: str
    topics: List[str]
    timestamp: datetime = Field(default_factory=datetime.now)
    
    # Agent metadata
    source_agent: str = "coordinator"
    agent_confidence: float = 0.8
    
    # Search metadata
    search_score: Optional[float] = None
    match_type: Optional[str] = None  # "vector_similarity" or "keyword"
    
    # Additional metadata
    metadata: Dict[str, Any] = {}
    
    # Provenance information (for assignment requirements)
    task_id: Optional[str] = None
    conversation_id: Optional[str] = None
    dependencies: List[str] = Field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for storage"""
        return {
            "id": self.id,
            "query": self.query,
            "response": self.response,
            "topics": self.topics,
            "timestamp": self.timestamp.isoformat(),
            "source_agent": self.source_agent,
            "agent_confidence": self.agent_confidence,
            "search_score": self.search_score,
            "match_type": self.match_type,
            "metadata": self.metadata,
            "task_id": self.task_id,
            "conversation_id": self.conversation_id,
            "dependencies": self.dependencies
        }
    
    def to_vector_text(self) -> str:
        """Convert to text for vector embedding"""
        return f"""
        Query: {self.query}
        Response: {self.response}
        Topics: {', '.join(self.topics)}
        Source: {self.source_agent}
        """
    
    def to_vector_metadata(self) -> Dict[str, Any]:
        """Convert to metadata for vector store"""
        return {
            "query": self.query,
            "response": self.response,
            "topics": self.topics,
            "source_agent": self.source_agent,
            "confidence": self.agent_confidence,
            "timestamp": self.timestamp.isoformat(),
            "type": "memory_record",
            "record_id": self.id
        }
    
    @classmethod
    def from_vector_result(cls, vector_result: Dict) -> Optional['MemoryRecord']:
        """Create MemoryRecord from vector search result"""
        try:
            metadata = vector_result.get("metadata", {})
            
            return cls(
                id=metadata.get("record_id", str(uuid.uuid4())),
                query=metadata.get("query", ""),
                response=metadata.get("response", ""),
                topics=metadata.get("topics", []),
                timestamp=datetime.fromisoformat(metadata.get("timestamp", datetime.now().isoformat())),
                source_agent=metadata.get("source_agent", "vector_store"),
                agent_confidence=metadata.get("confidence", 0.5),
                search_score=vector_result.get("score", 0.0),
                match_type="vector_similarity",
                metadata=metadata
            )
        except Exception as e:
            print(f"Error creating MemoryRecord from vector result: {e}")
            return None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'MemoryRecord':
        """Create MemoryRecord from dictionary"""
        # Handle timestamp conversion
        if "timestamp" in data and isinstance(data["timestamp"], str):
            data["timestamp"] = datetime.fromisoformat(data["timestamp"])
        
        return cls(**data)
    
    def update_search_metadata(self, score: float, match_type: str):
        """Update search metadata"""
        self.search_score = score
        self.match_type = match_type
    
    def get_summary(self) -> str:
        """Get a summary of the memory record"""
        topics_str = ', '.join(self.topics[:3])
        if len(self.topics) > 3:
            topics_str += f" (+{len(self.topics) - 3} more)"
        
        return f"[{self.source_agent}] {self.query[:50]}... (Topics: {topics_str})"
    
    def is_recent(self, hours: int = 24) -> bool:
        """Check if the record is recent"""
        age = datetime.now() - self.timestamp
        return age.total_seconds() < hours * 3600


# Example usage and testing
if __name__ == "__main__":
    # Create a sample memory record
    sample_record = MemoryRecord(
        query="What are neural networks?",
        response="Neural networks are computing systems inspired by biological neural networks.",
        topics=["neural networks", "machine learning", "ai"],
        source_agent="research_agent",
        agent_confidence=0.95,
        task_id="task_001",
        metadata={"retrieval_count": 1}
    )
    
    print("Sample Memory Record:")
    print(f"ID: {sample_record.id}")
    print(f"Query: {sample_record.query}")
    print(f"Topics: {sample_record.topics}")
    print(f"Confidence: {sample_record.agent_confidence}")
    print(f"Timestamp: {sample_record.timestamp}")
    
    # Convert to dictionary
    dict_record = sample_record.to_dict()
    print(f"\nDictionary representation keys: {list(dict_record.keys())}")
    
    # Create from dictionary
    restored_record = MemoryRecord.from_dict(dict_record)
    print(f"\nRestored record query: {restored_record.query}")
    
    # Get summary
    print(f"\nSummary: {sample_record.get_summary()}")
    
    # Check if recent
    print(f"Is recent: {sample_record.is_recent()}")
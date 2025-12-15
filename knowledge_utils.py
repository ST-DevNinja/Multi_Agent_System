"""
Utility functions for accessing the enhanced knowledge base
"""

import json
from typing import Dict, List, Any, Optional
from knowledge_base import KNOWLEDGE_BASE

class KnowledgeUtils:
    """Utilities for accessing and searching the knowledge base"""
    
    def __init__(self):
        self.kb = KNOWLEDGE_BASE
        
    def search_topic(self, query: str) -> Dict[str, Any]:
        """Search for a topic in the knowledge base"""
        query_lower = query.lower()
        results = {}
        
        # Check exact matches
        for topic, content in self.kb.items():
            if topic in query_lower:
                results[topic] = content
                
        # Check partial matches
        if not results:
            for topic, content in self.kb.items():
                topic_words = topic.split()
                if any(word in query_lower for word in topic_words):
                    results[topic] = content
                    
        return results
    
    def extract_keywords(self, query: str) -> List[str]:
        """Extract relevant keywords from query"""
        keywords = []
        query_lower = query.lower()
        
        # Check against all topics
        for topic in self.kb.keys():
            if topic in query_lower:
                keywords.append(topic)
                
        # Check subtopics
        subtopics = []
        for topic, content in self.kb.items():
            if isinstance(content, dict):
                for subtopic in content.keys():
                    if subtopic in query_lower:
                        subtopics.append(f"{topic}.{subtopic}")
                        
        return keywords + subtopics
    
    def get_topic_summary(self, topic: str) -> str:
        """Get a summary of a topic"""
        if topic not in self.kb:
            return f"Topic '{topic}' not found in knowledge base."
            
        content = self.kb[topic]
        summary = f"# {topic.replace('_', ' ').title()}\n\n"
        
        if isinstance(content, dict):
            for key, value in content.items():
                summary += f"## {key.replace('_', ' ').title()}\n"
                if isinstance(value, list):
                    summary += "- " + "\n- ".join([str(item) for item in value[:5]])
                    if len(value) > 5:
                        summary += f"\n... and {len(value) - 5} more items"
                elif isinstance(value, dict):
                    for subkey, subvalue in value.items():
                        summary += f"\n**{subkey}**: {subvalue}"
                else:
                    summary += str(value)
                summary += "\n\n"
        else:
            summary += str(content)
            
        return summary
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get statistics about the knowledge base"""
        stats = {
            "total_topics": len(self.kb),
            "topic_details": {}
        }
        
        for topic, content in self.kb.items():
            if isinstance(content, dict):
                stats["topic_details"][topic] = {
                    "subtopics": len(content),
                    "total_items": sum(len(v) if isinstance(v, list) else 1 
                                     for v in content.values() if v)
                }
            elif isinstance(content, list):
                stats["topic_details"][topic] = {
                    "items": len(content)
                }
                
        return stats
    
    def export_to_json(self, filename: str = "knowledge_base_export.json"):
        """Export knowledge base to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.kb, f, indent=2, ensure_ascii=False)
        return filename


# Quick usage examples
if __name__ == "__main__":
    utils = KnowledgeUtils()
    
    # Test search
    print("🔍 Testing knowledge base search...")
    results = utils.search_topic("neural networks")
    print(f"Found {len(results)} topic(s)")
    
    # Get statistics
    stats = utils.get_statistics()
    print(f"\n📊 Knowledge Base Statistics:")
    print(f"Total topics: {stats['total_topics']}")
    
    for topic, details in stats['topic_details'].items():
        print(f"  - {topic}: {details}")
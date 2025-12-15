import numpy as np
import faiss
import json
import os
from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer
import pickle

class VectorStore:
    def __init__(self):
        self.dimension = 384  # SentenceTransformer dimension
        self.index = faiss.IndexFlatL2(self.dimension)
        self.documents = []
        self.metadata = []
        self.model = None
        self.load_model()
        
        # Load existing data
        self.load_data()
    
    def load_model(self):
        """Load embedding model"""
        try:
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
        except:
            # Create a dummy model for testing
            self.model = None
    
    def get_embedding(self, text: str):
        """Get embedding for text"""
        if self.model:
            return self.model.encode([text])[0]
        else:
            # Fallback: random embedding (for testing)
            return np.random.randn(self.dimension).astype('float32')
    
    def store(self, text: str, metadata: Dict[str, Any]) -> str:
        """Store document with metadata"""
        embedding = self.get_embedding(text)
        embedding = embedding.reshape(1, -1).astype('float32')
        
        # Add to FAISS index
        self.index.add(embedding)
        
        # Store document and metadata
        doc_id = len(self.documents)
        self.documents.append(text)
        self.metadata.append(metadata)
        
        # Save data
        self.save_data()
        
        return str(doc_id)
    
    def search(self, query: str, k: int = 3) -> Dict:
        """Search for similar documents"""
        query_embedding = self.get_embedding(query)
        query_embedding = query_embedding.reshape(1, -1).astype('float32')
        
        # Search in FAISS
        distances, indices = self.index.search(query_embedding, k)
        
        results = {
            "documents": [],
            "metadatas": [],
            "distances": [],
            "indices": []
        }
        
        for i, idx in enumerate(indices[0]):
            if idx < len(self.documents) and idx >= 0:
                results["documents"].append([self.documents[idx]])
                results["metadatas"].append([self.metadata[idx]])
                results["distances"].append(float(distances[0][i]))
                results["indices"].append(int(idx))
        
        return results
    
    def search_by_topic(self, topic: str) -> List[Dict]:
        """Search by topic in metadata"""
        results = []
        for idx, meta in enumerate(self.metadata):
            if "topics" in meta and topic in meta["topics"]:
                results.append({
                    "document": self.documents[idx],
                    "metadata": meta,
                    "index": idx
                })
        return results
    
    def save_data(self):
        """Save documents and metadata"""
        data = {
            "documents": self.documents,
            "metadata": self.metadata
        }
        
        os.makedirs("data", exist_ok=True)
        
        # Save to JSON
        with open("data/documents.json", "w") as f:
            json.dump(data, f)
        
        # Save FAISS index
        faiss.write_index(self.index, "data/faiss.index")
    
    def load_data(self):
        """Load existing data"""
        try:
            # Load documents and metadata
            if os.path.exists("data/documents.json"):
                with open("data/documents.json", "r") as f:
                    data = json.load(f)
                    self.documents = data.get("documents", [])
                    self.metadata = data.get("metadata", [])
            
            # Load FAISS index
            if os.path.exists("data/faiss.index"):
                self.index = faiss.read_index("data/faiss.index")
            else:
                # Create new index
                self.index = faiss.IndexFlatL2(self.dimension)
                
                # Re-add existing documents to index
                if self.documents:
                    print(f"Rebuilding FAISS index with {len(self.documents)} documents...")
                    embeddings = []
                    for doc in self.documents:
                        embedding = self.get_embedding(doc)
                        embeddings.append(embedding)
                    
                    if embeddings:
                        embeddings = np.array(embeddings).astype('float32')
                        self.index.add(embeddings)
                
        except Exception as e:
            print(f"Error loading data: {e}")
            self.documents = []
            self.metadata = []
            self.index = faiss.IndexFlatL2(self.dimension)
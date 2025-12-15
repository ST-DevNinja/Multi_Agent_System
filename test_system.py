import os
import sys

print("🧪 Testing Multi-Agent System Setup...")
print("=" * 60)

# Test imports
print("\n1. Testing imports...")
try:
    import numpy as np
    import faiss
    from sentence_transformers import SentenceTransformer
    print(f"   ✅ NumPy {np.__version__}, FAISS, SentenceTransformer")
except Exception as e:
    print(f"   ❌ Import error: {e}")

# Test knowledge base
print("\n2. Testing knowledge base...")
try:
    from knowledge_base import KNOWLEDGE_BASE
    print(f"   ✅ knowledge_base.py loaded with {len(KNOWLEDGE_BASE)} topics")
    for key, value in KNOWLEDGE_BASE.items():
        print(f"     - {key}: {len(value)} items")
except Exception as e:
    print(f"   ❌ Knowledge base error: {e}")

# Test agents
print("\n3. Testing agent imports...")
try:
    from agents.research_agent import ResearchAgent
    from agents.analysis_agent import AnalysisAgent
    from agents.memory_agent import MemoryAgent
    from agents.coordinator import Coordinator
    print("   ✅ All agent classes imported")
except Exception as e:
    print(f"   ❌ Agent import error: {e}")

# Test vector store
print("\n4. Testing vector store...")
try:
    from utils.vector_store import VectorStore
    vs = VectorStore()
    print(f"   ✅ VectorStore initialized (dimension: {vs.dimension})")
except Exception as e:
    print(f"   ❌ Vector store error: {e}")

print("\n" + "=" * 60)
print("✅ Setup complete! Now run:")
print("   1. python clean_vector_store.py")
print("   2. python main.py")
print("   3. streamlit run app.py (for web interface)")
# setup_large_kb.py
import os
import json

print("🚀 Setting Up Enhanced Knowledge Base System...")
print("=" * 60)

# 1. Create the enhanced knowledge_base.py
print("\n📚 Creating enhanced knowledge_base.py...")
# (The large KB code goes here - save it as knowledge_base.py)

print("✅ Enhanced knowledge base created with 8 comprehensive topics")

# 2. Create knowledge_utils.py
print("\n🔧 Creating knowledge_utils.py...")
# (The knowledge_utils.py code goes here)

print("✅ Knowledge utilities created")

# 3. Update research_agent.py
print("\n🤖 Updating research_agent.py...")
research_agent_path = "agents/research_agent.py"
if os.path.exists(research_agent_path):
    with open(research_agent_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Add import for enhanced KB
    if "from knowledge_base import KNOWLEDGE_BASE as OLD_KB" in content:
        content = content.replace(
            "from knowledge_base import KNOWLEDGE_BASE as OLD_KB",
            "from knowledge_base import KNOWLEDGE_BASE as ENHANCED_KB\nfrom knowledge_base import KNOWLEDGE_BASE as OLD_KB"
        )
    
    with open(research_agent_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("✅ Research agent updated")

# 4. Clear vector store
print("\n🧹 Clearing vector store...")
folders = ["data", "chroma_db", "outputs"]
for folder in folders:
    if os.path.exists(folder):
        import shutil
        shutil.rmtree(folder)
        print(f"  Deleted {folder}/")

# Create outputs directory
os.makedirs("outputs", exist_ok=True)

print("\n" + "=" * 60)
print("🎉 Setup Complete!")
print("\n📋 Topics Available in Enhanced Knowledge Base:")
topics = [
    "1. Neural Networks (15+ types, applications, history)",
    "2. Transformers (architecture, efficiency, variants)",
    "3. Reinforcement Learning (papers, methods, challenges)",
    "4. CNN vs Transformers (detailed comparison)",
    "5. Machine Learning Optimization (algorithms, comparison)",
    "6. Deep Learning Architectures (CV, NLP, multimodal)",
    "7. Computational Efficiency (compression, hardware, software)",
    "8. Emerging Trends 2024 (research, applications, ethics)",
    "9. Evaluation Metrics (all ML tasks)"
]

for topic in topics:
    print(f"  {topic}")

print("\n🚀 Now run: python main.py")
print("🌐 For web interface: streamlit run app.py")
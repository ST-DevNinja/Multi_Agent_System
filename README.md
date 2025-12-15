# 🤖 Multi-Agent Research System

## 🎯 Overview
A multi-agent system with three specialized agents (Research, Analysis, Memory) coordinated by a Manager agent to answer complex AI research questions. This project demonstrates knowledge representation and reasoning through agent collaboration, structured memory, and vector similarity search.

## 🏗️ Architecture

User Query → Coordinator → [Research Agent] → [Analysis Agent] → [Memory Agent]
↓ ↓ ↓ ↓
Task Decomposition Knowledge Comparative Vector Store
Retrieval Analysis (FAISS + BERT)


### **System Components**
1. **Coordinator Agent** - Manages query analysis, task planning, and agent orchestration
2. **Research Agent** - Retrieves information from enhanced knowledge base (9 comprehensive topics)
3. **Analysis Agent** - Performs topic-specific analysis (efficiency, comparisons, methodologies)
4. **Memory Agent** - Manages conversation history with FAISS vector similarity search

## 🚀 Quick Start

### **Prerequisites**
- Python 3.8+
- pip package manager

### **Installation**
```bash
# Clone the repository
git clone <your-repo-url>
cd multi_agent_system

# Install dependencies
pip install -r requirements.txt


Running the System
1. Console Application (Required for Assignment)

# Run all 5 test scenarios
python main.py

# Check outputs
ls outputs/
# Outputs: simple_query.txt, complex_query.txt, memory_test.txt, multi_step.txt, collaborative.txt

2. Web Interface (Streamlit)
bash
streamlit run app.py
# Open browser to: http://localhost:8501
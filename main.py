from agents.coordinator import Coordinator
import os

def run_test_scenarios():
    """Run the 5 required test scenarios"""
    manager = Coordinator()
    
    queries = [
        ("simple_query", "What are the main types of neural networks?"),
        ("complex_query", "Research transformer architectures, analyze their computational efficiency, and summarize key trade-offs."),
        ("memory_test", "What did we discuss about neural networks earlier?"),
        ("multi_step", "Find recent papers on reinforcement learning, analyze their methodologies, and identify common challenges."),
        ("collaborative", "Compare CNNs and Transformers and recommend which is better.")
    ]
    
    # Create outputs directory if it doesn't exist
    if not os.path.exists("outputs"):
        os.makedirs("outputs")
    
    for query_name, query in queries:
        print(f"\n{'='*60}")
        print(f"QUERY: {query}")
        print(f"{'='*60}")
        
        response = manager.handle_query(query)
        
        print(f"\nRESPONSE:\n{response}")
        
        # Save to file
        with open(f"outputs/{query_name}.txt", "w", encoding="utf-8") as f:
            f.write(f"Query: {query}\n\n")
            f.write(f"Response:\n{response}\n")
        
        print(f"\n✓ Saved to outputs/{query_name}.txt")

if __name__ == "__main__":
    print("🤖 Multi-Agent System Starting...")
    print("Running 5 test scenarios as per assignment requirements...")
    run_test_scenarios()
    print("\n✅ All scenarios completed! Check outputs/ folder for results.")
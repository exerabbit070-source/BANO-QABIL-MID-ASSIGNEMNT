import sys
from src.agent.graph import app

def main():
    if len(sys.argv) < 2:
        print('Usage: python main.py "Your research topic here"')
        return
        
    topic = sys.argv[1]
    initial_state = {
        "topic": topic,
        "sources": [],
        "queries": [],
        "report": "",
        "review_status": "",
        "review_feedback": ""
    }
    
    print(f"Starting Agentic Research for: {topic}\n")
    
    # Runing the compiled LangGraph workflow
    result = app.invoke(initial_state)
    
    print("\n==================================================")
    print("============= RESEARCH REPORT COMPLETED ==============")
    print("==================================================\n")
    print(result.get("report", "No report was generated."))

if __name__ == "__main__":
    main()
import os
import argparse
from dotenv import load_dotenv
from src.agent import ResearchAgent

load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="AI Web Research Agent")
    parser.add_argument("topic", type=str, help="The research topic")
    parser.add_argument("--output", type=str, default="research_report.md", help="Output filename")
    
    args = parser.parse_args()
    
    print(f"🚀 Starting research on: {args.topic}")
    
    agent = ResearchAgent()
    try:
        report = agent.run_research(args.topic)
        
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(report)
            
        print(f"✅ Research complete! Report saved to {args.output}")
    except Exception as e:
        print(f"❌ Research failed: {str(e)}")

if __name__ == "__main__":
    main()

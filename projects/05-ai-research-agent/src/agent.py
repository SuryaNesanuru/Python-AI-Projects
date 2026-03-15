import os
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import load_tools, initialize_agent, AgentType
from langchain.schema import SystemMessage

class ResearchAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model=os.getenv("LLM_MODEL", "gpt-4-turbo-preview"),
            temperature=0
        )
        self.search = DuckDuckGoSearchRun()
        
    def run_research(self, topic: str) -> str:
        """Runs the research process on a given topic."""
        
        # Step 1: Initial Search
        print(f"🔍 Searching for information on '{topic}'...")
        search_results = self.search.run(topic)
        
        # Step 2: Synthesis and Report Generation
        print(f"📝 Synthesizing results and generating report...")
        
        system_prompt = SystemMessage(content="""
            You are a senior research analyst. 
            Your goal is to provide a comprehensive, objective, and well-structured research report.
            Use Markdown formatting.
            Include sections for: Executive Summary, Key Findings, Sources, and Conclusion.
        """)
        
        user_prompt = f"""
            Based on the following research data, generate a detailed report on: {topic}
            
            Research Data:
            {search_results}
            
            Format the report professionally in Markdown.
        """
        
        response = self.llm.invoke([system_prompt, user_prompt])
        return response.content

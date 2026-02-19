"""
Research Agent
Gathers raw information from multiple sources, verifies facts, and collects relevant data points
"""

from typing import Dict, Any
from .base_agent import BaseAgent


class ResearchAgent(BaseAgent):
    """
    Agent 1: Research Agent
    Responsibility: Gather raw information, verify facts, collect relevant data points
    """
    
    def __init__(self):
        super().__init__(
            name="Research Agent",
            role="Gathers raw information from multiple sources, verifies facts, and collects relevant data points"
        )
    
    def execute(self, input_data: Any, memory: Any, monitor: Any) -> Dict[str, Any]:
        """
        Execute research task on the given topic
        
        Args:
            input_data: Dictionary containing 'topic' or raw topic string
            memory: PipelineMemory instance for storing results
            monitor: PipelineMonitor instance for logging
        
        Returns:
            Dictionary containing research findings
        """
        monitor.log_agent_start(self.name, "Researching news topic")
        
        try:
            # Extract topic from input
            topic = input_data if isinstance(input_data, str) else input_data.get('topic', str(input_data))
            
            monitor.log_info(f"Research topic: {topic}")
            
            # System prompt defining the research agent's behavior
            system_prompt = """You are a Professional Research Agent in a news organization.

Your responsibilities:
1. Gather comprehensive information about the given topic
2. Identify multiple perspectives and angles
3. Collect relevant facts, statistics, and data points
4. Verify information credibility
5. Note potential sources and references
6. Identify key people, organizations, and events involved

Output a structured research report with:
- Main Topic Overview
- Key Facts and Statistics
- Multiple Perspectives
- Important Stakeholders
- Timeline of Events (if applicable)
- Questions that Need Answers
- Potential Sources for Verification

Be thorough, objective, and fact-focused."""

            user_prompt = f"""Research the following topic comprehensively:

TOPIC: {topic}

Provide a detailed research report with all relevant information, facts, and perspectives that would be needed to write a comprehensive news article."""

            # Call LLM for research
            monitor.log_info("Gathering information from sources...")
            research_output = self._call_llm(system_prompt, user_prompt, temperature=0.7)
            
            # Structure the research data
            research_data = {
                "topic": topic,
                "research_output": research_output,
                "agent": self.name,
                "status": "completed"
            }
            
            # Store in memory
            memory.store_research(research_data)
            
            monitor.log_success("Research completed successfully")
            monitor.log_agent_end(self.name, success=True)
            
            return research_data
        
        except Exception as e:
            monitor.log_error(f"Research failed: {str(e)}", e)
            monitor.log_agent_end(self.name, success=False)
            raise

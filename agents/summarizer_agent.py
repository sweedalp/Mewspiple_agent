"""
Summarizer Agent
Condenses information, filters noise, and identifies the most important elements of the story
"""

from typing import Dict, Any
from .base_agent import BaseAgent


class SummarizerAgent(BaseAgent):
    """
    Agent 2: Summarizer Agent
    Responsibility: Condense information, filter noise, identify most important story elements
    """
    
    def __init__(self):
        super().__init__(
            name="Summarizer Agent",
            role="Condenses information, filters noise, and identifies the most important elements of the story"
        )
    
    def execute(self, input_data: Any, memory: Any, monitor: Any) -> Dict[str, Any]:
        """
        Execute summarization task on research data
        
        Args:
            input_data: Research data from Research Agent (or from memory)
            memory: PipelineMemory instance for retrieving/storing results
            monitor: PipelineMonitor instance for logging
        
        Returns:
            Dictionary containing summarized and structured information
        """
        monitor.log_agent_start(self.name, "Summarizing and filtering research data")
        
        try:
            # Get research data from memory if not provided
            if input_data is None:
                research_memory = memory.get_research_data()
                if not research_memory:
                    raise ValueError("No research data available in memory")
                research_output = research_memory["content"]["research_output"]
                topic = research_memory["content"]["topic"]
            else:
                research_output = input_data.get("research_output")
                topic = input_data.get("topic")
            
            monitor.log_info("Analyzing research data...")
            
            # System prompt defining the summarizer agent's behavior
            system_prompt = """You are a Professional Summarizer Agent in a news organization.

Your responsibilities:
1. Condense large amounts of information into key points
2. Filter out noise, redundancy, and less relevant details
3. Identify the most newsworthy elements
4. Prioritize information by importance and impact
5. Extract the core narrative and story angles
6. Identify the lead (most important aspect)
7. Structure information hierarchically

Output a structured summary with:
- Story Lead (The most important point - what readers need to know first)
- Key Points (5-7 most critical facts in order of importance)
- Supporting Details (Important context and background)
- Quotes or Notable Statements (if available)
- Impact Analysis (Who is affected and how)
- Missing Information (Gaps that still need to be filled)

Be concise, prioritized, and focused on newsworthiness."""

            user_prompt = f"""Analyze the following research report and create a structured summary:

TOPIC: {topic}

RESEARCH DATA:
{research_output}

Create a clear, prioritized summary that identifies the most important story elements and filters out noise."""

            # Call LLM for summarization
            monitor.log_info("Extracting key story elements...")
            summary_output = self._call_llm(system_prompt, user_prompt, temperature=0.5)
            
            # Structure the summary data
            summary_data = {
                "topic": topic,
                "summary_output": summary_output,
                "agent": self.name,
                "status": "completed"
            }
            
            # Store in memory
            memory.store_summary(summary_data)
            
            monitor.log_success("Summarization completed successfully")
            monitor.log_agent_end(self.name, success=True)
            
            return summary_data
        
        except Exception as e:
            monitor.log_error(f"Summarization failed: {str(e)}", e)
            monitor.log_agent_end(self.name, success=False)
            raise

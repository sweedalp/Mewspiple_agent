"""
Reporter Agent
Produces the final narrative with proper structure, tone, and journalistic standards
"""

from typing import Dict, Any
from .base_agent import BaseAgent


class ReporterAgent(BaseAgent):
    """
    Agent 3: Reporter Agent
    Responsibility: Produce final narrative with proper structure, tone, and journalistic standards
    """
    
    def __init__(self):
        super().__init__(
            name="Reporter Agent",
            role="Produces the final narrative with proper structure, tone, and journalistic standards"
        )
    
    def execute(self, input_data: Any, memory: Any, monitor: Any) -> str:
        """
        Execute reporting task to create final news article
        
        Args:
            input_data: Summary data from Summarizer Agent (or from memory)
            memory: PipelineMemory instance for retrieving/storing results
            monitor: PipelineMonitor instance for logging
        
        Returns:
            Final news article as string
        """
        monitor.log_agent_start(self.name, "Writing final news article")
        
        try:
            # Get summary data from memory if not provided
            if input_data is None:
                summary_memory = memory.get_summary_data()
                if not summary_memory:
                    raise ValueError("No summary data available in memory")
                summary_output = summary_memory["content"]["summary_output"]
                topic = summary_memory["content"]["topic"]
            else:
                summary_output = input_data.get("summary_output")
                topic = input_data.get("topic")
            
            monitor.log_info("Crafting news article...")
            
            # System prompt defining the reporter agent's behavior
            system_prompt = """You are a Professional Reporter Agent in a news organization.

Your responsibilities:
1. Write clear, engaging, and accurate news articles
2. Follow journalistic standards and ethics
3. Use proper news article structure (inverted pyramid)
4. Maintain objective, professional tone
5. Write compelling leads and headlines
6. Ensure proper grammar, style, and readability
7. Include attribution where necessary

Article Structure:
1. HEADLINE: Attention-grabbing, informative (8-12 words)
2. LEAD PARAGRAPH: Most important information (Who, What, When, Where, Why)
3. BODY: Supporting details in descending order of importance
4. QUOTES: If available, integrate naturally
5. CONTEXT: Background information
6. CONCLUSION: Impact, next steps, or forward-looking statement

Writing Guidelines:
- Use active voice
- Short sentences and paragraphs
- Third-person perspective
- Objective tone
- Verify accuracy
- No personal opinions
- Professional language

Write a complete, publication-ready news article."""

            user_prompt = f"""Write a professional news article based on the following summary:

TOPIC: {topic}

STRUCTURED SUMMARY:
{summary_output}

Create a complete, publication-ready news article following journalistic standards."""

            # Call LLM for article writing
            monitor.log_info("Generating final article with journalistic standards...")
            final_article = self._call_llm(system_prompt, user_prompt, temperature=0.6, max_tokens=2500)
            
            # Store in memory
            memory.store_report(final_article)
            
            monitor.log_success("Article writing completed successfully")
            monitor.log_agent_end(self.name, success=True)
            
            return final_article
        
        except Exception as e:
            monitor.log_error(f"Article writing failed: {str(e)}", e)
            monitor.log_agent_end(self.name, success=False)
            raise

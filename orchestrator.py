"""
Agent Orchestrator for Multi-Agent News Pipeline
Coordinates the execution of specialized agents in the correct sequence
"""

from typing import Optional, Dict, Any
from agents import ResearchAgent, SummarizerAgent, ReporterAgent
from memory import PipelineMemory
from monitoring import PipelineMonitor


class NewsOrchestrator:
    """
    Orchestrates the multi-agent news pipeline.
    Manages agent coordination, data flow, and error handling.
    """
    
    def __init__(self, monitor: Optional[PipelineMonitor] = None):
        """
        Initialize the orchestrator with agents, memory, and monitoring
        
        Args:
            monitor: Optional PipelineMonitor instance (creates new one if not provided)
        """
        # Initialize monitoring
        self.monitor = monitor or PipelineMonitor()
        
        # Initialize memory system
        self.memory = PipelineMemory()
        
        # Initialize specialized agents
        self.research_agent = ResearchAgent()
        self.summarizer_agent = SummarizerAgent()
        self.reporter_agent = ReporterAgent()
        
        self.monitor.log_info("Orchestrator initialized with all agents")
    
    def run_pipeline(self, topic: str, save_to_file: bool = True) -> Dict[str, Any]:
        """
        Execute the complete news pipeline
        
        Args:
            topic: The news topic to research and write about
            save_to_file: Whether to save the final article to a file
        
        Returns:
            Dictionary containing pipeline results and metadata
        """
        self.monitor.start_pipeline()
        
        try:
            # Clear memory for fresh run
            self.memory.clear()
            self.memory.set_context("topic", topic)
            
            # Step 1: Research Agent
            self.monitor.log_info("Starting Phase 1: Research")
            research_result = self.research_agent.execute(
                input_data=topic,
                memory=self.memory,
                monitor=self.monitor
            )
            
            # Step 2: Summarizer Agent
            self.monitor.log_info("Starting Phase 2: Summarization")
            summary_result = self.summarizer_agent.execute(
                input_data=research_result,
                memory=self.memory,
                monitor=self.monitor
            )
            
            # Step 3: Reporter Agent
            self.monitor.log_info("Starting Phase 3: Article Writing")
            final_article = self.reporter_agent.execute(
                input_data=summary_result,
                memory=self.memory,
                monitor=self.monitor
            )
            
            # Save article to file if requested
            if save_to_file:
                filename = self._save_article(topic, final_article)
                self.monitor.log_success(f"Article saved to: {filename}")
            
            # Mark pipeline as complete
            self.monitor.end_pipeline(success=True)
            self.monitor.print_summary()
            
            # Return complete results
            return {
                "success": True,
                "topic": topic,
                "final_article": final_article,
                "research_data": research_result,
                "summary_data": summary_result,
                "memory": self.memory.get_summary(),
                "metrics": self.monitor.get_metrics()
            }
        
        except Exception as e:
            self.monitor.log_error(f"Pipeline execution failed: {str(e)}", e)
            self.monitor.end_pipeline(success=False)
            self.monitor.print_summary()
            
            return {
                "success": False,
                "error": str(e),
                "topic": topic,
                "memory": self.memory.get_summary(),
                "metrics": self.monitor.get_metrics()
            }
    
    def run_partial_pipeline(self, start_agent: str, input_data: Any) -> Dict[str, Any]:
        """
        Run the pipeline starting from a specific agent (useful for debugging)
        
        Args:
            start_agent: Name of agent to start from ('research', 'summarizer', or 'reporter')
            input_data: Input data for the starting agent
        
        Returns:
            Dictionary containing results from the partial pipeline
        """
        self.monitor.log_info(f"Running partial pipeline from: {start_agent}")
        
        try:
            if start_agent.lower() == 'summarizer':
                summary_result = self.summarizer_agent.execute(
                    input_data=input_data,
                    memory=self.memory,
                    monitor=self.monitor
                )
                final_article = self.reporter_agent.execute(
                    input_data=summary_result,
                    memory=self.memory,
                    monitor=self.monitor
                )
                return {"success": True, "final_article": final_article}
            
            elif start_agent.lower() == 'reporter':
                final_article = self.reporter_agent.execute(
                    input_data=input_data,
                    memory=self.memory,
                    monitor=self.monitor
                )
                return {"success": True, "final_article": final_article}
            
            else:
                # Default to full pipeline
                return self.run_pipeline(input_data)
        
        except Exception as e:
            self.monitor.log_error(f"Partial pipeline failed: {str(e)}", e)
            return {"success": False, "error": str(e)}
    
    def _save_article(self, topic: str, article: str) -> str:
        """
        Save the final article to a file
        
        Args:
            topic: The article topic (used for filename)
            article: The article content
        
        Returns:
            Filename where article was saved
        """
        import os
        import re
        from datetime import datetime
        
        # Create output directory if it doesn't exist
        output_dir = "output_articles"
        os.makedirs(output_dir, exist_ok=True)
        
        # Create safe filename from topic
        safe_topic = re.sub(r'[^\w\s-]', '', topic).strip()
        safe_topic = re.sub(r'[-\s]+', '_', safe_topic)[:50]  # Limit length
        
        # Add timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(output_dir, f"{safe_topic}_{timestamp}.txt")
        
        # Write article to file
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"TOPIC: {topic}\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*80 + "\n\n")
            f.write(article)
        
        return filename
    
    def get_memory_summary(self) -> Dict[str, Any]:
        """Get current memory state summary"""
        return self.memory.get_summary()
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get current pipeline metrics"""
        return self.monitor.get_metrics()

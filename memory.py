"""
Memory System for Multi-Agent News Pipeline
Provides shared memory and context management across agents
"""

from datetime import datetime
from typing import Dict, List, Any, Optional


class PipelineMemory:
    """
    Centralized memory system for the news pipeline.
    Stores intermediate results, context, and agent communications.
    """
    
    def __init__(self):
        self.research_data: Optional[Dict[str, Any]] = None
        self.summary_data: Optional[Dict[str, Any]] = None
        self.final_report: Optional[str] = None
        self.context: Dict[str, Any] = {}
        self.history: List[Dict[str, Any]] = []
        self.metadata: Dict[str, Any] = {
            "created_at": datetime.now().isoformat(),
            "pipeline_version": "1.0.0"
        }
    
    def store_research(self, data: Dict[str, Any]):
        """Store research agent output"""
        self.research_data = {
            "content": data,
            "timestamp": datetime.now().isoformat(),
            "agent": "research"
        }
        self._add_to_history("research", data)
    
    def store_summary(self, data: Dict[str, Any]):
        """Store summarizer agent output"""
        self.summary_data = {
            "content": data,
            "timestamp": datetime.now().isoformat(),
            "agent": "summarizer"
        }
        self._add_to_history("summarizer", data)
    
    def store_report(self, report: str):
        """Store final report from reporter agent"""
        self.final_report = report
        self._add_to_history("reporter", {"report": report})
    
    def get_research_data(self) -> Optional[Dict[str, Any]]:
        """Retrieve research data"""
        return self.research_data
    
    def get_summary_data(self) -> Optional[Dict[str, Any]]:
        """Retrieve summary data"""
        return self.summary_data
    
    def get_final_report(self) -> Optional[str]:
        """Retrieve final report"""
        return self.final_report
    
    def set_context(self, key: str, value: Any):
        """Set a context variable"""
        self.context[key] = value
    
    def get_context(self, key: str, default: Any = None) -> Any:
        """Get a context variable"""
        return self.context.get(key, default)
    
    def _add_to_history(self, agent: str, data: Any):
        """Add an entry to the history log"""
        self.history.append({
            "agent": agent,
            "timestamp": datetime.now().isoformat(),
            "data": data
        })
    
    def get_history(self) -> List[Dict[str, Any]]:
        """Get the full execution history"""
        return self.history
    
    def get_summary(self) -> Dict[str, Any]:
        """Get a summary of the memory state"""
        return {
            "has_research": self.research_data is not None,
            "has_summary": self.summary_data is not None,
            "has_report": self.final_report is not None,
            "history_length": len(self.history),
            "context_keys": list(self.context.keys()),
            "metadata": self.metadata
        }
    
    def clear(self):
        """Clear all memory (useful for new pipeline runs)"""
        self.research_data = None
        self.summary_data = None
        self.final_report = None
        self.context = {}
        self.history = []
        self.metadata["cleared_at"] = datetime.now().isoformat()

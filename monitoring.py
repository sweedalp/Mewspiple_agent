"""
Monitoring System for Multi-Agent News Pipeline
Provides logging, metrics, and error tracking
"""

import logging
import sys
from datetime import datetime
from typing import Dict, Any, Optional
from colorama import init, Fore, Style

# Initialize colorama for cross-platform colored output
init(autoreset=True)


class PipelineMonitor:
    """
    Monitoring and logging system for the news pipeline.
    Provides structured logging with color-coded output and metrics tracking.
    """
    
    def __init__(self, log_level: str = "INFO"):
        self.logger = self._setup_logger(log_level)
        self.metrics: Dict[str, Any] = {
            "start_time": None,
            "end_time": None,
            "agent_executions": {},
            "errors": [],
            "warnings": []
        }
    
    def _setup_logger(self, log_level: str) -> logging.Logger:
        """Setup structured logger with colored output"""
        logger = logging.getLogger("NewsPipeline")
        logger.setLevel(getattr(logging, log_level.upper()))
        
        # Clear any existing handlers
        logger.handlers = []
        
        # Create console handler
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(getattr(logging, log_level.upper()))
        
        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        
        logger.addHandler(handler)
        return logger
    
    def start_pipeline(self):
        """Mark the start of a pipeline execution"""
        self.metrics["start_time"] = datetime.now()
        self._print_colored(
            f"\n{'='*60}\n🚀 Starting Multi-Agent News Pipeline\n{'='*60}",
            Fore.CYAN
        )
    
    def end_pipeline(self, success: bool = True):
        """Mark the end of a pipeline execution"""
        self.metrics["end_time"] = datetime.now()
        duration = (self.metrics["end_time"] - self.metrics["start_time"]).total_seconds()
        
        if success:
            self._print_colored(
                f"\n{'='*60}\n✅ Pipeline Completed Successfully in {duration:.2f}s\n{'='*60}\n",
                Fore.GREEN
            )
        else:
            self._print_colored(
                f"\n{'='*60}\n❌ Pipeline Failed after {duration:.2f}s\n{'='*60}\n",
                Fore.RED
            )
    
    def log_agent_start(self, agent_name: str, task: str):
        """Log the start of an agent's execution"""
        self.metrics["agent_executions"][agent_name] = {
            "start_time": datetime.now(),
            "task": task
        }
        self._print_colored(
            f"\n{'─'*60}\n🤖 {agent_name.upper()} AGENT\n{'─'*60}",
            Fore.YELLOW
        )
        self.logger.info(f"Starting {agent_name}: {task}")
    
    def log_agent_end(self, agent_name: str, success: bool = True):
        """Log the end of an agent's execution"""
        if agent_name in self.metrics["agent_executions"]:
            start_time = self.metrics["agent_executions"][agent_name]["start_time"]
            duration = (datetime.now() - start_time).total_seconds()
            self.metrics["agent_executions"][agent_name]["duration"] = duration
            self.metrics["agent_executions"][agent_name]["success"] = success
            
            if success:
                self._print_colored(
                    f"✓ {agent_name.capitalize()} completed in {duration:.2f}s",
                    Fore.GREEN
                )
            else:
                self._print_colored(
                    f"✗ {agent_name.capitalize()} failed after {duration:.2f}s",
                    Fore.RED
                )
    
    def log_info(self, message: str, prefix: str = "ℹ"):
        """Log an info message"""
        self.logger.info(message)
        print(f"{Fore.CYAN}{prefix} {message}{Style.RESET_ALL}")
    
    def log_success(self, message: str, prefix: str = "✓"):
        """Log a success message"""
        self.logger.info(message)
        print(f"{Fore.GREEN}{prefix} {message}{Style.RESET_ALL}")
    
    def log_warning(self, message: str, prefix: str = "⚠"):
        """Log a warning message"""
        self.logger.warning(message)
        self.metrics["warnings"].append({
            "message": message,
            "timestamp": datetime.now().isoformat()
        })
        print(f"{Fore.YELLOW}{prefix} {message}{Style.RESET_ALL}")
    
    def log_error(self, message: str, error: Optional[Exception] = None, prefix: str = "✗"):
        """Log an error message"""
        self.logger.error(message)
        self.metrics["errors"].append({
            "message": message,
            "error": str(error) if error else None,
            "timestamp": datetime.now().isoformat()
        })
        print(f"{Fore.RED}{prefix} {message}{Style.RESET_ALL}")
        if error:
            self.logger.error(f"Error details: {str(error)}")
    
    def _print_colored(self, message: str, color: str):
        """Print a colored message"""
        print(f"{color}{message}{Style.RESET_ALL}")
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get current metrics"""
        return self.metrics
    
    def print_summary(self):
        """Print a summary of the pipeline execution"""
        self._print_colored("\n📊 EXECUTION SUMMARY", Fore.CYAN)
        self._print_colored("─" * 60, Fore.CYAN)
        
        for agent, data in self.metrics["agent_executions"].items():
            status = "✓" if data.get("success", False) else "✗"
            duration = data.get("duration", 0)
            color = Fore.GREEN if data.get("success", False) else Fore.RED
            self._print_colored(
                f"{status} {agent.capitalize()}: {duration:.2f}s",
                color
            )
        
        if self.metrics["warnings"]:
            self._print_colored(f"\n⚠ Total Warnings: {len(self.metrics['warnings'])}", Fore.YELLOW)
        
        if self.metrics["errors"]:
            self._print_colored(f"✗ Total Errors: {len(self.metrics['errors'])}", Fore.RED)

"""
Base Agent Class for the News Pipeline
Provides common functionality for all agents
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from openai import AzureOpenAI
from config import Config


class BaseAgent(ABC):
    """
    Abstract base class for all agents in the pipeline.
    Provides Azure OpenAI client and common utilities.
    """
    
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.client = self._initialize_client()
    
    def _initialize_client(self) -> AzureOpenAI:
        """Initialize Azure OpenAI client"""
        return AzureOpenAI(
            api_key=Config.AZURE_OPENAI_API_KEY,
            api_version=Config.API_VERSION,
            azure_endpoint=Config.AZURE_OPENAI_ENDPOINT
        )
    
    def _call_llm(self, system_prompt: str, user_prompt: str, 
                  temperature: float = None, max_tokens: int = None) -> str:
        """
        Call Azure OpenAI LLM with retry logic
        """
        temperature = temperature or Config.TEMPERATURE
        max_tokens = max_tokens or Config.MAX_TOKENS
        
        for attempt in range(Config.MAX_RETRIES):
            try:
                response = self.client.chat.completions.create(
                    model=Config.AZURE_DEPLOYMENT_NAME,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=temperature,
                    max_tokens=max_tokens,
                    timeout=Config.TIMEOUT
                )
                return response.choices[0].message.content
            
            except Exception as e:
                if attempt == Config.MAX_RETRIES - 1:
                    raise Exception(f"Failed after {Config.MAX_RETRIES} attempts: {str(e)}")
                continue
    
    @abstractmethod
    def execute(self, input_data: Any, memory: Any, monitor: Any) -> Dict[str, Any]:
        """
        Execute the agent's task.
        Must be implemented by each specific agent.
        """
        pass
    
    def get_info(self) -> Dict[str, str]:
        """Get agent information"""
        return {
            "name": self.name,
            "role": self.role
        }

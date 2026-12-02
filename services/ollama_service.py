"""
Ollama service for LLM interactions
"""

import ollama
from typing import Dict, Any, Optional
import json

class OllamaService:
    """Service class to handle Ollama LLM interactions"""
    
    def __init__(self, model_name: str = "llama3.2"):
        """
        Initialize Ollama service
        
        Args:
            model_name: Name of the Ollama model to use
        """
        self.model_name = model_name
        self.client = ollama
        
    def check_connection(self) -> tuple[bool, str]:
        """
        Check if Ollama server is running and model is available
        
        Returns:
            (is_connected, message)
        """
        try:
            # Try to list available models
            models_response = self.client.list()
            
            # Handle different response formats
            if hasattr(models_response, 'models'):
                models_list = models_response.models
            elif isinstance(models_response, dict):
                models_list = models_response.get('models', [])
            else:
                models_list = []
            
            # Extract model names
            model_names = []
            for model in models_list:
                if hasattr(model, 'model'):
                    model_names.append(model.model)
                elif isinstance(model, dict):
                    model_names.append(model.get('name', model.get('model', '')))
            
            if not model_names:
                return False, "No models found. Please run: ollama pull llama3.2"
            
            # Check if our specific model exists
            model_exists = any(self.model_name in name for name in model_names)
            
            if not model_exists:
                return False, f"Model '{self.model_name}' not found. Available: {', '.join(model_names[:3])}"
            
            return True, f"Connected to Ollama. Using model: {self.model_name}"
            
        except Exception as e:
            return False, f"Cannot connect to Ollama server: {str(e)}"
    
    def chat(self, prompt: str, temperature: float = 0.3) -> Optional[str]:
        """
        Send a chat request to Ollama
        
        Args:
            prompt: The prompt to send
            temperature: Temperature for generation (lower = more deterministic)
            
        Returns:
            Response text or None if error
        """
        try:
            response = self.client.chat(
                model=self.model_name,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                options={
                    "temperature": temperature,
                    "num_predict": 500,  # Limit response length
                },
                format="json"  # Request JSON format
            )
            
            if response and 'message' in response and 'content' in response['message']:
                return response['message']['content']
            
            return None
            
        except Exception as e:
            print(f"Ollama chat error: {str(e)}")
            return None
    
    def generate_json_response(self, prompt: str) -> Optional[Dict[str, Any]]:
        """
        Generate a JSON response from Ollama
        
        Args:
            prompt: The prompt requesting JSON output
            
        Returns:
            Parsed JSON dict or None if error
        """
        from utils.helpers import parse_json_response
        
        response_text = self.chat(prompt, temperature=0.3)
        
        if not response_text:
            return None
        
        # Try to parse the response as JSON
        parsed = parse_json_response(response_text)
        
        return parsed
    
    def analyze_single_review(self, review_text: str, platform: str) -> Optional[Dict[str, Any]]:
        """
        Analyze a single review
        
        Args:
            review_text: The review text
            platform: Platform name (Zomato/Swiggy)
            
        Returns:
            Analysis dict or None
        """
        from utils.prompts import get_single_review_prompt
        
        prompt = get_single_review_prompt(review_text, platform)
        return self.generate_json_response(prompt)
    
    def get_batch_insights(self, total_reviews: int, positive_count: int,
                          negative_count: int, neutral_count: int,
                          common_issues: str, common_praises: str) -> Optional[Dict[str, Any]]:
        """
        Get insights from batch review analysis
        
        Args:
            total_reviews: Total number of reviews
            positive_count: Count of positive reviews
            negative_count: Count of negative reviews
            neutral_count: Count of neutral reviews
            common_issues: String listing common issues
            common_praises: String listing common praises
            
        Returns:
            Insights dict or None
        """
        from utils.prompts import get_batch_analysis_prompt
        
        prompt = get_batch_analysis_prompt(
            total_reviews, positive_count, negative_count, neutral_count,
            common_issues, common_praises
        )
        
        return self.generate_json_response(prompt)
    
    def get_business_recommendations(self, total_reviews: int, positive_count: int,
                                    negative_count: int, neutral_count: int,
                                    positive_percent: float, negative_percent: float,
                                    neutral_percent: float, top_issues: str,
                                    top_praises: str) -> Optional[Dict[str, Any]]:
        """
        Generate business recommendations based on review analysis
        
        Args:
            Analysis parameters
            
        Returns:
            Recommendations dict or None
        """
        from utils.prompts import get_business_recommendations_prompt
        
        prompt = get_business_recommendations_prompt(
            total_reviews, positive_count, negative_count, neutral_count,
            positive_percent, negative_percent, neutral_percent,
            top_issues, top_praises
        )
        
        return self.generate_json_response(prompt)

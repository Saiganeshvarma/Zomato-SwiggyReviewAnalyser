"""
Sentiment analysis service
"""

from typing import Dict, Any, List
from services.ollama_service import OllamaService

class SentimentService:
    """Service for sentiment analysis operations"""
    
    def __init__(self, ollama_service: OllamaService):
        """
        Initialize sentiment service
        
        Args:
            ollama_service: Instance of OllamaService
        """
        self.ollama_service = ollama_service
    
    def analyze_review(self, review_text: str, platform: str) -> Dict[str, Any]:
        """
        Analyze a single review for sentiment and insights
        
        Args:
            review_text: The review text
            platform: Platform name (Zomato/Swiggy)
            
        Returns:
            Analysis result dict with sentiment and details
        """
        # Get analysis from Ollama
        analysis = self.ollama_service.analyze_single_review(review_text, platform)
        
        if not analysis:
            # Return default structure if analysis fails
            return {
                'sentiment': 'Neutral',
                'confidence_score': 0.0,
                'food_quality': 'Not Mentioned',
                'delivery_experience': 'Not Mentioned',
                'packaging_quality': 'Not Mentioned',
                'pricing_feedback': 'Not Mentioned',
                'customer_service': 'Not Mentioned',
                'keywords': [],
                'main_issue': 'Analysis failed',
                'summary': 'Unable to analyze this review'
            }
        
        return analysis
    
    def get_sentiment_counts(self, reviews_data: List[Dict[str, Any]]) -> Dict[str, int]:
        """
        Count sentiments from analyzed reviews
        
        Args:
            reviews_data: List of analyzed review dicts
            
        Returns:
            Dict with sentiment counts
        """
        counts = {
            'Positive': 0,
            'Negative': 0,
            'Neutral': 0
        }
        
        for review in reviews_data:
            sentiment = review.get('sentiment', 'Neutral')
            if sentiment in counts:
                counts[sentiment] += 1
        
        return counts
    
    def extract_common_issues(self, reviews_data: List[Dict[str, Any]]) -> List[str]:
        """
        Extract common issues from negative reviews
        
        Args:
            reviews_data: List of analyzed review dicts
            
        Returns:
            List of common issues
        """
        issues = []
        
        for review in reviews_data:
            if review.get('sentiment') == 'Negative':
                main_issue = review.get('main_issue', '')
                if main_issue and main_issue not in ['Analysis failed', 'Not mentioned']:
                    issues.append(main_issue)
        
        return issues
    
    def extract_common_praises(self, reviews_data: List[Dict[str, Any]]) -> List[str]:
        """
        Extract common praises from positive reviews
        
        Args:
            reviews_data: List of analyzed review dicts
            
        Returns:
            List of common praises
        """
        praises = []
        
        for review in reviews_data:
            if review.get('sentiment') == 'Positive':
                main_issue = review.get('main_issue', '')
                if main_issue and main_issue not in ['Analysis failed', 'Not mentioned']:
                    praises.append(main_issue)
        
        return praises
    
    def get_category_sentiment_breakdown(self, reviews_data: List[Dict[str, Any]]) -> Dict[str, Dict[str, int]]:
        """
        Get sentiment breakdown by category
        
        Args:
            reviews_data: List of analyzed review dicts
            
        Returns:
            Dict with category-wise sentiment counts
        """
        from utils.helpers import aggregate_feedback_by_category
        return aggregate_feedback_by_category(reviews_data)
    
    def calculate_average_confidence(self, reviews_data: List[Dict[str, Any]]) -> float:
        """
        Calculate average confidence score across all reviews
        
        Args:
            reviews_data: List of analyzed review dicts
            
        Returns:
            Average confidence score
        """
        if not reviews_data:
            return 0.0
        
        total_confidence = sum(review.get('confidence_score', 0.0) for review in reviews_data)
        return round(total_confidence / len(reviews_data), 2)

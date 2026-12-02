"""
Review processing service
"""

import pandas as pd
from typing import List, Dict, Any, Optional
from services.sentiment_service import SentimentService
from utils.helpers import (
    normalize_dataframe_columns, 
    validate_csv_file,
    extract_keywords_from_reviews
)

class ReviewService:
    """Service for processing and analyzing reviews"""
    
    def __init__(self, sentiment_service: SentimentService):
        """
        Initialize review service
        
        Args:
            sentiment_service: Instance of SentimentService
        """
        self.sentiment_service = sentiment_service
        self.analyzed_reviews = []
    
    def process_single_review(self, review_text: str, platform: str) -> Dict[str, Any]:
        """
        Process a single review
        
        Args:
            review_text: The review text
            platform: Platform name (Zomato/Swiggy)
            
        Returns:
            Analysis result
        """
        analysis = self.sentiment_service.analyze_review(review_text, platform)
        
        # Add original review and platform to result
        analysis['original_review'] = review_text
        analysis['platform'] = platform
        
        return analysis
    
    def process_batch_reviews(self, df: pd.DataFrame, 
                            progress_callback=None) -> tuple[List[Dict[str, Any]], str]:
        """
        Process multiple reviews from a DataFrame
        
        Args:
            df: DataFrame with 'review' and 'platform' columns
            progress_callback: Optional callback function for progress updates
            
        Returns:
            (list of analyzed reviews, error message if any)
        """
        # Normalize column names
        df = normalize_dataframe_columns(df)
        
        # Validate CSV
        is_valid, error_msg = validate_csv_file(df)
        if not is_valid:
            return [], error_msg
        
        analyzed_reviews = []
        total_reviews = len(df)
        
        for idx, row in df.iterrows():
            review_text = str(row['review']).strip()
            platform = str(row['platform']).strip()
            
            # Skip empty reviews
            if not review_text or review_text.lower() in ['nan', 'none', '']:
                continue
            
            # Analyze review
            analysis = self.process_single_review(review_text, platform)
            analyzed_reviews.append(analysis)
            
            # Update progress
            if progress_callback:
                progress = (idx + 1) / total_reviews
                progress_callback(progress)
        
        self.analyzed_reviews = analyzed_reviews
        return analyzed_reviews, ""
    
    def get_analysis_summary(self, reviews_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate summary statistics from analyzed reviews
        
        Args:
            reviews_data: List of analyzed reviews
            
        Returns:
            Summary dict with key metrics
        """
        sentiment_counts = self.sentiment_service.get_sentiment_counts(reviews_data)
        total_reviews = len(reviews_data)
        
        # Calculate percentages
        percentages = {
            'positive_percent': round((sentiment_counts['Positive'] / total_reviews * 100), 1) if total_reviews > 0 else 0,
            'negative_percent': round((sentiment_counts['Negative'] / total_reviews * 100), 1) if total_reviews > 0 else 0,
            'neutral_percent': round((sentiment_counts['Neutral'] / total_reviews * 100), 1) if total_reviews > 0 else 0
        }
        
        # Extract insights
        common_issues = self.sentiment_service.extract_common_issues(reviews_data)
        common_praises = self.sentiment_service.extract_common_praises(reviews_data)
        keywords = extract_keywords_from_reviews(reviews_data)
        
        # Platform-wise breakdown
        platform_breakdown = self._get_platform_breakdown(reviews_data)
        
        # Category breakdown
        category_breakdown = self.sentiment_service.get_category_sentiment_breakdown(reviews_data)
        
        return {
            'total_reviews': total_reviews,
            'sentiment_counts': sentiment_counts,
            'percentages': percentages,
            'common_issues': common_issues[:5],  # Top 5
            'common_praises': common_praises[:5],  # Top 5
            'top_keywords': keywords[:10],  # Top 10
            'platform_breakdown': platform_breakdown,
            'category_breakdown': category_breakdown,
            'average_confidence': self.sentiment_service.calculate_average_confidence(reviews_data)
        }
    
    def _get_platform_breakdown(self, reviews_data: List[Dict[str, Any]]) -> Dict[str, Dict[str, int]]:
        """
        Get sentiment breakdown by platform
        
        Args:
            reviews_data: List of analyzed reviews
            
        Returns:
            Platform-wise sentiment counts
        """
        platform_data = {}
        
        for review in reviews_data:
            platform = review.get('platform', 'Unknown')
            sentiment = review.get('sentiment', 'Neutral')
            
            if platform not in platform_data:
                platform_data[platform] = {
                    'Positive': 0,
                    'Negative': 0,
                    'Neutral': 0
                }
            
            platform_data[platform][sentiment] += 1
        
        return platform_data
    
    def get_reviews_dataframe(self, reviews_data: List[Dict[str, Any]]) -> pd.DataFrame:
        """
        Convert analyzed reviews to DataFrame for export
        
        Args:
            reviews_data: List of analyzed reviews
            
        Returns:
            DataFrame with review analysis
        """
        if not reviews_data:
            return pd.DataFrame()
        
        # Flatten the data for DataFrame
        flattened_data = []
        
        for review in reviews_data:
            flattened_data.append({
                'Review': review.get('original_review', ''),
                'Platform': review.get('platform', ''),
                'Sentiment': review.get('sentiment', ''),
                'Confidence': review.get('confidence_score', 0.0),
                'Food Quality': review.get('food_quality', ''),
                'Delivery': review.get('delivery_experience', ''),
                'Packaging': review.get('packaging_quality', ''),
                'Pricing': review.get('pricing_feedback', ''),
                'Customer Service': review.get('customer_service', ''),
                'Main Issue/Praise': review.get('main_issue', ''),
                'Summary': review.get('summary', '')
            })
        
        return pd.DataFrame(flattened_data)

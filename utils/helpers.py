"""
Helper utility functions
"""

import json
import re
from typing import Dict, Any, List
import pandas as pd

def clean_json_response(response_text: str) -> str:
    """
    Clean the LLM response to extract valid JSON
    Removes markdown code blocks and extra text
    """
    # Remove markdown code blocks
    response_text = re.sub(r'```json\s*', '', response_text)
    response_text = re.sub(r'```\s*', '', response_text)
    
    # Try to find JSON object in the response
    json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
    if json_match:
        return json_match.group(0)
    
    return response_text.strip()

def parse_json_response(response_text: str) -> Dict[str, Any]:
    """
    Parse JSON response from LLM with error handling
    """
    try:
        cleaned = clean_json_response(response_text)
        return json.loads(cleaned)
    except json.JSONDecodeError as e:
        print(f"JSON Parse Error: {e}")
        print(f"Response text: {response_text[:200]}")
        return None

def validate_csv_file(df: pd.DataFrame) -> tuple[bool, str]:
    """
    Validate uploaded CSV file for required columns
    Returns: (is_valid, error_message)
    """
    required_columns = ['review', 'platform']
    
    if df.empty:
        return False, "CSV file is empty"
    
    # Check for required columns (case-insensitive)
    df_columns_lower = [col.lower() for col in df.columns]
    
    for col in required_columns:
        if col not in df_columns_lower:
            return False, f"Missing required column: '{col}'. CSV must have 'review' and 'platform' columns."
    
    return True, ""

def normalize_dataframe_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Normalize column names to lowercase and handle common variations
    """
    # Convert all column names to lowercase
    df.columns = df.columns.str.lower().str.strip()
    
    # Handle common column name variations
    column_mapping = {
        'reviews': 'review',
        'comment': 'review',
        'feedback': 'review',
        'text': 'review',
        'platforms': 'platform',
        'source': 'platform',
        'app': 'platform'
    }
    
    df.rename(columns=column_mapping, inplace=True)
    
    return df

def get_sentiment_color(sentiment: str) -> str:
    """
    Return color code for sentiment
    """
    sentiment_colors = {
        'Positive': '#28a745',
        'Negative': '#dc3545',
        'Neutral': '#ffc107'
    }
    return sentiment_colors.get(sentiment, '#6c757d')

def calculate_sentiment_percentages(sentiment_counts: Dict[str, int]) -> Dict[str, float]:
    """
    Calculate percentage distribution of sentiments
    """
    total = sum(sentiment_counts.values())
    if total == 0:
        return {k: 0.0 for k in sentiment_counts.keys()}
    
    return {k: round((v / total) * 100, 2) for k, v in sentiment_counts.items()}

def extract_keywords_from_reviews(reviews_data: List[Dict[str, Any]]) -> List[str]:
    """
    Extract and count keywords from multiple review analyses
    """
    keyword_frequency = {}
    
    for review in reviews_data:
        if 'keywords' in review and review['keywords']:
            for keyword in review['keywords']:
                keyword_lower = keyword.lower()
                keyword_frequency[keyword_lower] = keyword_frequency.get(keyword_lower, 0) + 1
    
    # Sort by frequency and return top keywords
    sorted_keywords = sorted(keyword_frequency.items(), key=lambda x: x[1], reverse=True)
    return [kw[0] for kw in sorted_keywords[:10]]

def aggregate_feedback_by_category(reviews_data: List[Dict[str, Any]]) -> Dict[str, Dict[str, int]]:
    """
    Aggregate feedback across different categories
    """
    categories = ['food_quality', 'delivery_experience', 'packaging_quality', 
                  'pricing_feedback', 'customer_service']
    
    aggregated = {cat: {'Positive': 0, 'Negative': 0, 'Neutral': 0, 'Not Mentioned': 0} 
                  for cat in categories}
    
    for review in reviews_data:
        for category in categories:
            if category in review:
                feedback = review[category]
                if feedback in aggregated[category]:
                    aggregated[category][feedback] += 1
    
    return aggregated

def format_percentage(value: float) -> str:
    """Format percentage value for display"""
    return f"{value:.1f}%"

def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to specified length with ellipsis"""
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."

def create_sample_csv_data() -> pd.DataFrame:
    """
    Create sample data for demonstration
    """
    sample_data = {
        'review': [
            "The biryani was absolutely delicious! Great packaging and quick delivery.",
            "Food arrived cold after 2 hours. Very disappointed with the service.",
            "Average food quality. Nothing special but not bad either.",
            "Excellent taste and portion size. Will order again!",
            "Terrible experience. Food was stale and delivery person was rude.",
            "Good food but slightly overpriced for the quantity.",
            "Fresh ingredients and amazing flavors. Highly recommend!",
            "Delivery was late but food quality made up for it.",
            "Packaging was poor. Food spilled all over the bag.",
            "Best butter chicken I've had from delivery apps!"
        ],
        'platform': ['Zomato', 'Swiggy', 'Zomato', 'Swiggy', 'Zomato', 
                    'Swiggy', 'Zomato', 'Swiggy', 'Zomato', 'Swiggy']
    }
    
    return pd.DataFrame(sample_data)

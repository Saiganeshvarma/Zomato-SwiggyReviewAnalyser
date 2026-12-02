"""
Prompt templates for Ollama LLM interactions
"""

SINGLE_REVIEW_ANALYSIS_PROMPT = """You are an expert restaurant review analyzer. Analyze the customer review below and respond with ONLY a valid JSON object.

Review: {review_text}
Platform: {platform}

Return a JSON object with these exact fields:
{{
    "sentiment": "Positive" or "Negative" or "Neutral",
    "confidence_score": number between 0.0 and 1.0,
    "food_quality": "Positive" or "Negative" or "Neutral" or "Not Mentioned",
    "delivery_experience": "Positive" or "Negative" or "Neutral" or "Not Mentioned",
    "packaging_quality": "Positive" or "Negative" or "Neutral" or "Not Mentioned",
    "pricing_feedback": "Positive" or "Negative" or "Neutral" or "Not Mentioned",
    "customer_service": "Positive" or "Negative" or "Neutral" or "Not Mentioned",
    "keywords": ["word1", "word2", "word3"],
    "main_issue": "brief description",
    "summary": "1-2 sentence summary"
}}

Rules:
- Output ONLY the JSON object
- No markdown, no code blocks, no extra text
- Use double quotes for strings
- confidence_score must be a decimal number
- keywords must be a list of strings from the review

Analyze now:
"""

BATCH_ANALYSIS_PROMPT = """
You are analyzing multiple restaurant reviews to identify patterns and insights.

Here are the aggregated results from {total_reviews} reviews:
- Positive: {positive_count}
- Negative: {negative_count}
- Neutral: {neutral_count}

Common issues mentioned:
{common_issues}

Common praises mentioned:
{common_praises}

Based on this data, provide a JSON response with:

{{
    "top_complaints": ["complaint1", "complaint2", "complaint3"],
    "top_praises": ["praise1", "praise2", "praise3"],
    "overall_sentiment_summary": "Brief summary of overall customer sentiment",
    "critical_areas": ["area1", "area2", "area3"]
}}

Return ONLY the JSON object, no markdown formatting or additional text.
"""

BUSINESS_RECOMMENDATIONS_PROMPT = """
You are a business consultant analyzing restaurant feedback data.

Analysis Summary:
- Total Reviews: {total_reviews}
- Positive: {positive_count} ({positive_percent}%)
- Negative: {negative_count} ({negative_percent}%)
- Neutral: {neutral_count} ({neutral_percent}%)

Top Issues:
{top_issues}

Top Praises:
{top_praises}

Based on this analysis, provide actionable business recommendations in JSON format:

{{
    "recommendations": [
        {{
            "priority": "High/Medium/Low",
            "category": "Delivery/Food Quality/Packaging/Service/Pricing",
            "action": "Specific actionable recommendation",
            "expected_impact": "Brief description of expected impact"
        }}
    ],
    "quick_wins": ["Easy to implement improvement 1", "Easy to implement improvement 2"],
    "long_term_strategies": ["Strategic improvement 1", "Strategic improvement 2"]
}}

Return ONLY the JSON object, no markdown formatting or additional text.
"""

def get_single_review_prompt(review_text: str, platform: str) -> str:
    """Generate prompt for single review analysis"""
    return SINGLE_REVIEW_ANALYSIS_PROMPT.format(
        review_text=review_text,
        platform=platform
    )

def get_batch_analysis_prompt(total_reviews: int, positive_count: int, 
                              negative_count: int, neutral_count: int,
                              common_issues: str, common_praises: str) -> str:
    """Generate prompt for batch review analysis"""
    return BATCH_ANALYSIS_PROMPT.format(
        total_reviews=total_reviews,
        positive_count=positive_count,
        negative_count=negative_count,
        neutral_count=neutral_count,
        common_issues=common_issues,
        common_praises=common_praises
    )

def get_business_recommendations_prompt(total_reviews: int, positive_count: int,
                                       negative_count: int, neutral_count: int,
                                       positive_percent: float, negative_percent: float,
                                       neutral_percent: float, top_issues: str,
                                       top_praises: str) -> str:
    """Generate prompt for business recommendations"""
    return BUSINESS_RECOMMENDATIONS_PROMPT.format(
        total_reviews=total_reviews,
        positive_count=positive_count,
        negative_count=negative_count,
        neutral_count=neutral_count,
        positive_percent=positive_percent,
        negative_percent=negative_percent,
        neutral_percent=neutral_percent,
        top_issues=top_issues,
        top_praises=top_praises
    )

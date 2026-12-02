"""
Dashboard components and layouts
"""

import streamlit as st
from typing import Dict, Any, List
from components.charts import (
    create_sentiment_pie_chart,
    create_platform_comparison_chart,
    create_category_heatmap,
    create_keyword_bar_chart,
    create_confidence_gauge,
    create_sentiment_trend_chart
)

def render_metric_cards(summary: Dict[str, Any]):
    """
    Render metric cards showing key statistics
    
    Args:
        summary: Analysis summary dict
    """
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="📊 Total Reviews",
            value=summary['total_reviews']
        )
    
    with col2:
        st.metric(
            label="😊 Positive",
            value=summary['sentiment_counts']['Positive'],
            delta=f"{summary['percentages']['positive_percent']}%"
        )
    
    with col3:
        st.metric(
            label="😞 Negative",
            value=summary['sentiment_counts']['Negative'],
            delta=f"{summary['percentages']['negative_percent']}%",
            delta_color="inverse"
        )
    
    with col4:
        st.metric(
            label="😐 Neutral",
            value=summary['sentiment_counts']['Neutral'],
            delta=f"{summary['percentages']['neutral_percent']}%"
        )

def render_sentiment_charts(summary: Dict[str, Any], reviews_data: List[Dict[str, Any]]):
    """
    Render sentiment analysis charts
    
    Args:
        summary: Analysis summary dict
        reviews_data: List of analyzed reviews
    """
    col1, col2 = st.columns(2)
    
    with col1:
        # Sentiment pie chart
        pie_chart = create_sentiment_pie_chart(summary['sentiment_counts'])
        st.plotly_chart(pie_chart, use_container_width=True)
    
    with col2:
        # Confidence gauge
        gauge_chart = create_confidence_gauge(summary['average_confidence'])
        st.plotly_chart(gauge_chart, use_container_width=True)
    
    # Platform comparison
    if summary['platform_breakdown']:
        platform_chart = create_platform_comparison_chart(summary['platform_breakdown'])
        st.plotly_chart(platform_chart, use_container_width=True)
    
    # Sentiment trend
    if len(reviews_data) > 1:
        trend_chart = create_sentiment_trend_chart(reviews_data)
        st.plotly_chart(trend_chart, use_container_width=True)

def render_category_analysis(summary: Dict[str, Any]):
    """
    Render category-wise sentiment analysis
    
    Args:
        summary: Analysis summary dict
    """
    st.subheader("📋 Category-wise Analysis")
    
    # Category heatmap
    if summary['category_breakdown']:
        heatmap = create_category_heatmap(summary['category_breakdown'])
        st.plotly_chart(heatmap, use_container_width=True)
    
    # Detailed category breakdown
    with st.expander("View Detailed Category Breakdown"):
        for category, sentiments in summary['category_breakdown'].items():
            category_name = category.replace('_', ' ').title()
            st.write(f"**{category_name}:**")
            
            cols = st.columns(4)
            for idx, (sentiment, count) in enumerate(sentiments.items()):
                if count > 0:
                    cols[idx % 4].metric(sentiment, count)

def render_insights_section(summary: Dict[str, Any]):
    """
    Render insights and common themes section
    
    Args:
        summary: Analysis summary dict
    """
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔴 Common Complaints")
        if summary['common_issues']:
            for idx, issue in enumerate(summary['common_issues'], 1):
                st.write(f"{idx}. {issue}")
        else:
            st.info("No significant complaints found")
    
    with col2:
        st.subheader("🟢 Common Praises")
        if summary['common_praises']:
            for idx, praise in enumerate(summary['common_praises'], 1):
                st.write(f"{idx}. {praise}")
        else:
            st.info("No significant praises found")
    
    # Keywords
    if summary['top_keywords']:
        st.subheader("🔑 Top Keywords")
        keyword_chart = create_keyword_bar_chart(summary['top_keywords'])
        st.plotly_chart(keyword_chart, use_container_width=True)

def render_single_review_analysis(analysis: Dict[str, Any]):
    """
    Render analysis results for a single review
    
    Args:
        analysis: Review analysis dict
    """
    # Sentiment header with color
    sentiment = analysis.get('sentiment', 'Neutral')
    confidence = analysis.get('confidence_score', 0.0)
    
    if sentiment == 'Positive':
        st.success(f"**Sentiment:** {sentiment} (Confidence: {confidence:.2f})")
    elif sentiment == 'Negative':
        st.error(f"**Sentiment:** {sentiment} (Confidence: {confidence:.2f})")
    else:
        st.warning(f"**Sentiment:** {sentiment} (Confidence: {confidence:.2f})")
    
    # Summary
    st.subheader("📝 Summary")
    st.write(analysis.get('summary', 'No summary available'))
    
    # Detailed breakdown
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🍽️ Detailed Analysis")
        st.write(f"**Food Quality:** {analysis.get('food_quality', 'Not Mentioned')}")
        st.write(f"**Delivery Experience:** {analysis.get('delivery_experience', 'Not Mentioned')}")
        st.write(f"**Packaging Quality:** {analysis.get('packaging_quality', 'Not Mentioned')}")
        st.write(f"**Pricing Feedback:** {analysis.get('pricing_feedback', 'Not Mentioned')}")
        st.write(f"**Customer Service:** {analysis.get('customer_service', 'Not Mentioned')}")
    
    with col2:
        st.subheader("🎯 Key Insights")
        st.write(f"**Main Issue/Praise:** {analysis.get('main_issue', 'Not specified')}")
        
        keywords = analysis.get('keywords', [])
        if keywords:
            st.write("**Keywords:**")
            st.write(", ".join(keywords))
        else:
            st.write("**Keywords:** None identified")

def render_business_recommendations(recommendations: Dict[str, Any]):
    """
    Render AI-generated business recommendations
    
    Args:
        recommendations: Recommendations dict from AI
    """
    st.header("💼 AI-Generated Business Recommendations")
    
    if not recommendations:
        st.warning("Unable to generate recommendations at this time.")
        return
    
    # Priority recommendations
    if 'recommendations' in recommendations:
        st.subheader("🎯 Priority Actions")
        
        for idx, rec in enumerate(recommendations['recommendations'], 1):
            priority = rec.get('priority', 'Medium')
            category = rec.get('category', 'General')
            action = rec.get('action', '')
            impact = rec.get('expected_impact', '')
            
            # Priority color coding
            if priority == 'High':
                priority_color = "🔴"
            elif priority == 'Medium':
                priority_color = "🟡"
            else:
                priority_color = "🟢"
            
            with st.expander(f"{priority_color} {priority} Priority - {category}"):
                st.write(f"**Action:** {action}")
                st.write(f"**Expected Impact:** {impact}")
    
    # Quick wins
    if 'quick_wins' in recommendations and recommendations['quick_wins']:
        st.subheader("⚡ Quick Wins")
        for idx, win in enumerate(recommendations['quick_wins'], 1):
            st.write(f"{idx}. {win}")
    
    # Long-term strategies
    if 'long_term_strategies' in recommendations and recommendations['long_term_strategies']:
        st.subheader("📈 Long-term Strategies")
        for idx, strategy in enumerate(recommendations['long_term_strategies'], 1):
            st.write(f"{idx}. {strategy}")

def render_welcome_dashboard():
    """
    Render welcome screen when no data is available
    """
    st.title("🍽️ Zomato & Swiggy Review Analyzer")
    
    st.markdown("""
    ### Welcome to the AI-Powered Review Analysis Platform
    
    This application helps restaurant owners and managers understand customer feedback 
    from Zomato and Swiggy using advanced AI analysis powered by Llama 3.2.
    
    #### Features:
    - 📊 **Sentiment Analysis** - Classify reviews as Positive, Negative, or Neutral
    - 🔍 **Detailed Insights** - Analyze food quality, delivery, packaging, and more
    - 📈 **Batch Processing** - Analyze multiple reviews at once
    - 💡 **AI Recommendations** - Get actionable business insights
    - 📉 **Visual Dashboards** - Interactive charts and metrics
    
    #### Getting Started:
    1. Use the sidebar to navigate to "Analyze Single Review" or "Bulk Review Analysis"
    2. Enter or upload your customer reviews
    3. View detailed AI-powered analysis and insights
    4. Get business recommendations based on the feedback
    
    #### Technology Stack:
    - **AI Model:** Llama 3.2 (via Ollama)
    - **Frontend:** Streamlit
    - **Visualization:** Plotly
    - **Analysis:** 100% Local - No cloud APIs needed
    """)
    
    st.info("👈 Use the sidebar to get started!")

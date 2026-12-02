"""
Chart and visualization components using Plotly
"""

import plotly.graph_objects as go
import plotly.express as px
from typing import Dict, List, Any

def create_sentiment_pie_chart(sentiment_counts: Dict[str, int]) -> go.Figure:
    """
    Create a pie chart for sentiment distribution
    
    Args:
        sentiment_counts: Dict with sentiment counts
        
    Returns:
        Plotly figure
    """
    labels = list(sentiment_counts.keys())
    values = list(sentiment_counts.values())
    
    colors = {
        'Positive': '#28a745',
        'Negative': '#dc3545',
        'Neutral': '#ffc107'
    }
    
    color_list = [colors.get(label, '#6c757d') for label in labels]
    
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        marker=dict(colors=color_list),
        textinfo='label+percent',
        textfont_size=14,
        hole=0.3
    )])
    
    fig.update_layout(
        title="Sentiment Distribution",
        showlegend=True,
        height=400
    )
    
    return fig

def create_platform_comparison_chart(platform_breakdown: Dict[str, Dict[str, int]]) -> go.Figure:
    """
    Create a grouped bar chart comparing sentiments across platforms
    
    Args:
        platform_breakdown: Platform-wise sentiment counts
        
    Returns:
        Plotly figure
    """
    platforms = list(platform_breakdown.keys())
    
    positive_counts = [platform_breakdown[p].get('Positive', 0) for p in platforms]
    negative_counts = [platform_breakdown[p].get('Negative', 0) for p in platforms]
    neutral_counts = [platform_breakdown[p].get('Neutral', 0) for p in platforms]
    
    fig = go.Figure(data=[
        go.Bar(name='Positive', x=platforms, y=positive_counts, marker_color='#28a745'),
        go.Bar(name='Negative', x=platforms, y=negative_counts, marker_color='#dc3545'),
        go.Bar(name='Neutral', x=platforms, y=neutral_counts, marker_color='#ffc107')
    ])
    
    fig.update_layout(
        title="Platform-wise Sentiment Comparison",
        xaxis_title="Platform",
        yaxis_title="Number of Reviews",
        barmode='group',
        height=400
    )
    
    return fig

def create_category_heatmap(category_breakdown: Dict[str, Dict[str, int]]) -> go.Figure:
    """
    Create a heatmap showing sentiment across different categories
    
    Args:
        category_breakdown: Category-wise sentiment counts
        
    Returns:
        Plotly figure
    """
    categories = list(category_breakdown.keys())
    sentiments = ['Positive', 'Negative', 'Neutral']
    
    # Prepare data matrix
    data_matrix = []
    for sentiment in sentiments:
        row = [category_breakdown[cat].get(sentiment, 0) for cat in categories]
        data_matrix.append(row)
    
    # Clean up category names for display
    display_categories = [cat.replace('_', ' ').title() for cat in categories]
    
    fig = go.Figure(data=go.Heatmap(
        z=data_matrix,
        x=display_categories,
        y=sentiments,
        colorscale='RdYlGn',
        text=data_matrix,
        texttemplate='%{text}',
        textfont={"size": 12},
        colorbar=dict(title="Count")
    ))
    
    fig.update_layout(
        title="Sentiment Analysis by Category",
        xaxis_title="Category",
        yaxis_title="Sentiment",
        height=400
    )
    
    return fig

def create_keyword_bar_chart(keywords: List[str], top_n: int = 10) -> go.Figure:
    """
    Create a horizontal bar chart of top keywords
    
    Args:
        keywords: List of keywords (already sorted by frequency)
        top_n: Number of top keywords to display
        
    Returns:
        Plotly figure
    """
    # Take top N keywords
    top_keywords = keywords[:top_n]
    
    # Create dummy frequency values (since we only have sorted list)
    # In real implementation, you'd track actual frequencies
    frequencies = list(range(len(top_keywords), 0, -1))
    
    fig = go.Figure(data=[
        go.Bar(
            x=frequencies,
            y=top_keywords,
            orientation='h',
            marker=dict(
                color=frequencies,
                colorscale='Viridis'
            ),
            text=frequencies,
            textposition='auto'
        )
    ])
    
    fig.update_layout(
        title=f"Top {top_n} Keywords from Reviews",
        xaxis_title="Frequency",
        yaxis_title="Keywords",
        height=400,
        yaxis=dict(autorange="reversed")
    )
    
    return fig

def create_confidence_gauge(average_confidence: float) -> go.Figure:
    """
    Create a gauge chart showing average confidence score
    
    Args:
        average_confidence: Average confidence score (0-1)
        
    Returns:
        Plotly figure
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=average_confidence * 100,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Average Confidence Score"},
        delta={'reference': 70},
        gauge={
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 75], 'color': "gray"},
                {'range': [75, 100], 'color': "lightblue"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig.update_layout(height=300)
    
    return fig

def create_sentiment_trend_chart(reviews_data: List[Dict[str, Any]]) -> go.Figure:
    """
    Create a line chart showing sentiment trend over reviews
    
    Args:
        reviews_data: List of analyzed reviews
        
    Returns:
        Plotly figure
    """
    # Create cumulative sentiment counts
    positive_cumulative = []
    negative_cumulative = []
    neutral_cumulative = []
    
    pos_count = neg_count = neu_count = 0
    
    for review in reviews_data:
        sentiment = review.get('sentiment', 'Neutral')
        if sentiment == 'Positive':
            pos_count += 1
        elif sentiment == 'Negative':
            neg_count += 1
        else:
            neu_count += 1
        
        positive_cumulative.append(pos_count)
        negative_cumulative.append(neg_count)
        neutral_cumulative.append(neu_count)
    
    review_numbers = list(range(1, len(reviews_data) + 1))
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=review_numbers, y=positive_cumulative,
        mode='lines', name='Positive',
        line=dict(color='#28a745', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=review_numbers, y=negative_cumulative,
        mode='lines', name='Negative',
        line=dict(color='#dc3545', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=review_numbers, y=neutral_cumulative,
        mode='lines', name='Neutral',
        line=dict(color='#ffc107', width=2)
    ))
    
    fig.update_layout(
        title="Cumulative Sentiment Trend",
        xaxis_title="Review Number",
        yaxis_title="Cumulative Count",
        height=400,
        hovermode='x unified'
    )
    
    return fig

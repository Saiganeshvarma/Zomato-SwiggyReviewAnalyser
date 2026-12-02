"""
Main Streamlit Application for Zomato & Swiggy Review Analyzer
"""

import streamlit as st
import pandas as pd
from services.ollama_service import OllamaService
from services.sentiment_service import SentimentService
from services.review_service import ReviewService
from components.dashboard import (
    render_metric_cards,
    render_sentiment_charts,
    render_category_analysis,
    render_insights_section,
    render_single_review_analysis,
    render_business_recommendations,
    render_welcome_dashboard
)
from utils.helpers import create_sample_csv_data

# Page configuration
st.set_page_config(
    page_title="Zomato & Swiggy Review Analyzer",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        margin: 1rem 0;
    }
    .error-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize services in session state
def initialize_services():
    """Initialize all services and store in session state"""
    if 'ollama_service' not in st.session_state:
        st.session_state.ollama_service = OllamaService(model_name="llama3.2")
    
    if 'sentiment_service' not in st.session_state:
        st.session_state.sentiment_service = SentimentService(st.session_state.ollama_service)
    
    if 'review_service' not in st.session_state:
        st.session_state.review_service = ReviewService(st.session_state.sentiment_service)
    
    if 'analyzed_reviews' not in st.session_state:
        st.session_state.analyzed_reviews = []
    
    if 'summary_data' not in st.session_state:
        st.session_state.summary_data = None

def check_ollama_connection():
    """Check if Ollama is connected and show status"""
    is_connected, message = st.session_state.ollama_service.check_connection()
    
    if is_connected:
        st.sidebar.success(f"✅ {message}")
        return True
    else:
        st.sidebar.error(f"❌ {message}")
        st.sidebar.info("""
        **Setup Instructions:**
        1. Install Ollama: https://ollama.ai
        2. Run: `ollama pull llama3.2`
        3. Start Ollama server
        4. Refresh this page
        """)
        return False

def main():
    """Main application function"""
    
    # Initialize services
    initialize_services()
    
    # Sidebar navigation
    st.sidebar.title("🍽️ Navigation")
    
    # Check Ollama connection
    is_connected = check_ollama_connection()
    
    st.sidebar.markdown("---")
    
    # Navigation menu
    menu_options = [
        "🏠 Dashboard",
        "📝 Analyze Single Review",
        "📊 Bulk Review Analysis",
        "💼 Business Insights"
    ]
    
    selected_page = st.sidebar.radio("Select Page", menu_options)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### About")
    st.sidebar.info("""
    This app analyzes restaurant reviews from Zomato and Swiggy using AI.
    
    **Features:**
    - Sentiment Analysis
    - Detailed Review Insights
    - Batch Processing
    - Business Recommendations
    """)
    
    # Main content based on selection
    if not is_connected:
        st.error("⚠️ Ollama is not connected. Please check the sidebar for setup instructions.")
        return
    
    if selected_page == "🏠 Dashboard":
        render_dashboard_page()
    elif selected_page == "📝 Analyze Single Review":
        render_single_review_page()
    elif selected_page == "📊 Bulk Review Analysis":
        render_bulk_analysis_page()
    elif selected_page == "💼 Business Insights":
        render_business_insights_page()

def render_dashboard_page():
    """Render main dashboard page"""
    if st.session_state.summary_data and st.session_state.analyzed_reviews:
        st.title("🍽️ Review Analysis Dashboard")
        
        # Metric cards
        render_metric_cards(st.session_state.summary_data)
        
        st.markdown("---")
        
        # Sentiment charts
        st.subheader("📊 Sentiment Analysis")
        render_sentiment_charts(
            st.session_state.summary_data,
            st.session_state.analyzed_reviews
        )
        
        st.markdown("---")
        
        # Category analysis
        render_category_analysis(st.session_state.summary_data)
        
        st.markdown("---")
        
        # Insights
        st.subheader("💡 Key Insights")
        render_insights_section(st.session_state.summary_data)
        
    else:
        render_welcome_dashboard()

def render_single_review_page():
    """Render single review analysis page"""
    st.title("📝 Analyze Single Review")
    st.write("Enter a customer review to get detailed AI-powered analysis")
    
    # Input form
    with st.form("single_review_form"):
        col1, col2 = st.columns([3, 1])
        
        with col1:
            review_text = st.text_area(
                "Customer Review",
                height=150,
                placeholder="Enter the review text here..."
            )
        
        with col2:
            platform = st.selectbox(
                "Platform",
                ["Zomato", "Swiggy"]
            )
        
        submit_button = st.form_submit_button("🔍 Analyze Review")
    
    if submit_button:
        if not review_text or len(review_text.strip()) < 10:
            st.error("Please enter a valid review (at least 10 characters)")
            return
        
        with st.spinner("Analyzing review with AI... This may take a few seconds."):
            try:
                # Analyze review
                analysis = st.session_state.review_service.process_single_review(
                    review_text, platform
                )
                
                # Display original review
                st.subheader("📄 Original Review")
                st.info(f"**Platform:** {platform}\n\n{review_text}")
                
                st.markdown("---")
                
                # Display analysis
                st.subheader("🤖 AI Analysis Results")
                render_single_review_analysis(analysis)
                
                st.success("✅ Analysis completed successfully!")
                
            except Exception as e:
                st.error(f"❌ Error analyzing review: {str(e)}")

def render_bulk_analysis_page():
    """Render bulk review analysis page"""
    st.title("📊 Bulk Review Analysis")
    st.write("Upload a CSV file with multiple reviews for batch analysis")
    
    # CSV format instructions
    with st.expander("📋 CSV Format Instructions"):
        st.write("""
        Your CSV file should have the following columns:
        - **review** (or reviews, comment, feedback, text): The review text
        - **platform** (or platforms, source, app): Either "Zomato" or "Swiggy"
        
        Example:
        ```
        review,platform
        "Great food and fast delivery",Zomato
        "Food was cold and late",Swiggy
        ```
        """)
        
        # Sample CSV download
        sample_df = create_sample_csv_data()
        csv_data = sample_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Sample CSV",
            data=csv_data,
            file_name="sample_reviews.csv",
            mime="text/csv"
        )
    
    # File upload
    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=['csv'],
        help="Upload a CSV file with 'review' and 'platform' columns"
    )
    
    if uploaded_file is not None:
        try:
            # Read CSV
            df = pd.read_csv(uploaded_file)
            
            st.success(f"✅ File uploaded successfully! Found {len(df)} reviews.")
            
            # Show preview
            with st.expander("👀 Preview Data"):
                st.dataframe(df.head(10))
            
            # Analyze button
            if st.button("🚀 Start Analysis", type="primary"):
                analyze_bulk_reviews(df)
        
        except Exception as e:
            st.error(f"❌ Error reading CSV file: {str(e)}")

def analyze_bulk_reviews(df: pd.DataFrame):
    """Analyze bulk reviews from DataFrame"""
    
    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    def update_progress(progress):
        progress_bar.progress(progress)
        status_text.text(f"Analyzing reviews... {int(progress * 100)}% complete")
    
    try:
        # Process reviews
        with st.spinner("Processing reviews..."):
            analyzed_reviews, error_msg = st.session_state.review_service.process_batch_reviews(
                df,
                progress_callback=update_progress
            )
        
        if error_msg:
            st.error(f"❌ Error: {error_msg}")
            return
        
        if not analyzed_reviews:
            st.warning("⚠️ No valid reviews found to analyze")
            return
        
        # Generate summary
        status_text.text("Generating insights...")
        summary = st.session_state.review_service.get_analysis_summary(analyzed_reviews)
        
        # Store in session state
        st.session_state.analyzed_reviews = analyzed_reviews
        st.session_state.summary_data = summary
        
        # Clear progress
        progress_bar.empty()
        status_text.empty()
        
        # Show success message
        st.success(f"✅ Successfully analyzed {len(analyzed_reviews)} reviews!")
        
        # Display summary
        st.markdown("---")
        st.subheader("📊 Analysis Summary")
        
        render_metric_cards(summary)
        
        st.markdown("---")
        
        # Show charts
        render_sentiment_charts(summary, analyzed_reviews)
        
        # Download results
        st.markdown("---")
        st.subheader("💾 Download Results")
        
        results_df = st.session_state.review_service.get_reviews_dataframe(analyzed_reviews)
        csv_results = results_df.to_csv(index=False)
        
        st.download_button(
            label="📥 Download Analysis Results (CSV)",
            data=csv_results,
            file_name="review_analysis_results.csv",
            mime="text/csv"
        )
        
        st.info("💡 Navigate to 'Dashboard' or 'Business Insights' to see more detailed analysis!")
        
    except Exception as e:
        st.error(f"❌ Error during analysis: {str(e)}")
        progress_bar.empty()
        status_text.empty()

def render_business_insights_page():
    """Render business insights and recommendations page"""
    st.title("💼 Business Insights & Recommendations")
    
    if not st.session_state.summary_data or not st.session_state.analyzed_reviews:
        st.warning("⚠️ No analysis data available. Please analyze reviews first.")
        st.info("👈 Go to 'Bulk Review Analysis' to analyze reviews")
        return
    
    summary = st.session_state.summary_data
    
    # Show current statistics
    st.subheader("📊 Current Performance")
    render_metric_cards(summary)
    
    st.markdown("---")
    
    # Insights section
    st.subheader("💡 Key Findings")
    render_insights_section(summary)
    
    st.markdown("---")
    
    # Generate recommendations button
    if st.button("🤖 Generate AI Recommendations", type="primary"):
        generate_recommendations()

def generate_recommendations():
    """Generate AI-powered business recommendations"""
    
    summary = st.session_state.summary_data
    
    with st.spinner("Generating AI-powered recommendations... This may take a moment."):
        try:
            # Prepare data for recommendations
            total_reviews = summary['total_reviews']
            positive_count = summary['sentiment_counts']['Positive']
            negative_count = summary['sentiment_counts']['Negative']
            neutral_count = summary['sentiment_counts']['Neutral']
            
            positive_percent = summary['percentages']['positive_percent']
            negative_percent = summary['percentages']['negative_percent']
            neutral_percent = summary['percentages']['neutral_percent']
            
            # Format issues and praises
            top_issues = "\n".join([f"- {issue}" for issue in summary['common_issues'][:5]])
            top_praises = "\n".join([f"- {praise}" for praise in summary['common_praises'][:5]])
            
            # Get recommendations from AI
            recommendations = st.session_state.ollama_service.get_business_recommendations(
                total_reviews, positive_count, negative_count, neutral_count,
                positive_percent, negative_percent, neutral_percent,
                top_issues, top_praises
            )
            
            if recommendations:
                st.markdown("---")
                render_business_recommendations(recommendations)
            else:
                st.error("❌ Unable to generate recommendations. Please try again.")
        
        except Exception as e:
            st.error(f"❌ Error generating recommendations: {str(e)}")

if __name__ == "__main__":
    main()

import streamlit as st
from scraper import fetch_news_links, get_article_text
from transformers import pipeline

# Load the AI model (BART is great for summaries)
@st.cache_resource
def load_model():
    return pipeline("summarization", model="facebook/bart-large-cnn")

summarizer = load_model()

st.title("🚀 Pro AI News Summarizer")
st.markdown("Fetching the latest tech news and summarizing them using AI.")

if st.button("Fetch & Summarize Latest News"):
    with st.spinner("Scraping and thinking..."):
        urls = fetch_news_links()
        
        for url in urls:
            st.write(f"**Source:** {url}")
            
            # 1. Scrape
            raw_text = get_article_text(url)
            
            # 2. Summarize (keeping text within model limits)
            input_text = raw_text[:1024] 
            summary = summarizer(input_text, max_length=100, min_length=30, do_sample=False)
            
            # 3. Display
            st.success(summary[0]['summary_text'])
            st.divider()
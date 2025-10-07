import streamlit as st
import os
import google.generativeai as genai
from apiKey import google_gemini_api_key

# --- API & MODEL CONFIGURATION ---

# Configure Google Gemini client for text generation
genai.configure(api_key=google_gemini_api_key)
text_model = genai.GenerativeModel("gemini-2.5-flash")

# --- FUNCTIONS ---
def generate_blog(blog_title, keywords, num_words, blog_style):
    """
    Generates a blog post using the Gemini API based on user inputs, including style.
    """
    prompt = f"Write a blog post in a '{blog_style}' style, titled '{blog_title}' with the following keywords: {keywords}. The blog should be approximately {num_words} words long."
    response = text_model.generate_content(prompt)
    return response.text

# --- STREAMLIT APP ---
st.set_page_config(layout="wide")
st.title("BlogCraft : Your AI Blog Writing Companion")
st.subheader("Now You Can Craft Perfect Blogs in Minutes with AI-Powered Writing!")

with st.sidebar:
    st.title("Blog Detail")
    st.subheader("Enter The Details Of The Blog You Want To Create")
    blog_title_input = st.text_input("Blog Title")
    keywords_input = st.text_area("Keywords (comma separated)")
    num_words_input = st.slider("Number of Words", min_value=100, max_value=2000, step=100)
    
    # Add a dropdown for tone and style selection
    style_input = st.selectbox(
        "Select Writing Style",
        ("Professional", "Casual", "Humorous", "Informative", "SEO-Optimized")
    )
    
    submit_button = st.button("Generate Blog")

if submit_button:
    if blog_title_input and keywords_input:
        with st.spinner(f"Generating a '{style_input}' blog for you..."):
            blog_content = generate_blog(blog_title_input, keywords_input, num_words_input, style_input)

        st.title("Your Generated Blog Post")
        st.write(blog_content)
    else:
        st.error("Please provide a blog title and keywords.")

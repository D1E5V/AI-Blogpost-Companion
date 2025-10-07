# BlogCraft: Your AI Blog Writing Companion

BlogCraft is a web application built with Streamlit that helps you generate high-quality blog posts in seconds. Powered by Google's Gemini Pro, it can take a title, keywords, and a desired writing style, and produce a complete blog post tailored to your specifications.

## Features

- **AI-Powered Content Generation:** Utilizes the Google Gemini Pro model to generate well-written and coherent blog posts.
- **Customizable Inputs:** Specify the blog title, relevant keywords, and the desired word count.
- **Tone and Style Selection:** Choose from a variety of writing styles to match your brand's voice:
  - Professional
  - Casual
  - Humorous
  - Informative
  - SEO-Optimized
- **Simple & Interactive UI:** An easy-to-use interface built with Streamlit, allowing for quick content generation.

## Setup and Installation

Follow these steps to get BlogCraft running on your local machine.

### Prerequisites

- Python 3.8 or higher
- An API key for the Google Gemini API. You can get one from [Google AI Studio](https://aistudio.google.com/).

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd <your-repository-directory>
```

### 2. Install Dependencies

This project's dependencies are listed in the `requirements.txt` file. You can install them all using pip:

```bash
pip install -r requirements.txt
```

### 3. Configure Your API Key

You need to provide your Google Gemini API key to the application.

1.  Open the `apiKey.py` file.
2.  You will see a variable named `google_gemini_api_key`.
3.  Replace the placeholder value with your actual API key.

```python
# Example apiKey.py
google_gemini_api_key = "AIzaSy...your...actual...key"
```

## How to Run the Application

Once you have completed the setup, you can run the application using the following command in your terminal:

```bash
streamlit run app.py
```

This will start the Streamlit server and open the BlogCraft application in your default web browser.

## How to Use BlogCraft

1.  **Open the application** in your browser.
2.  On the **left sidebar**, you will find the "Blog Detail" section.
3.  **Enter the Blog Title** you want to write about.
4.  **Provide Keywords** related to your topic, separated by commas.
5.  Use the slider to set the approximate **Number of Words** for the blog post.
6.  Select a **Writing Style** from the dropdown menu.
7.  Click the **"Generate Blog"** button.
8.  Wait a few moments, and your generated blog post will appear on the main screen.
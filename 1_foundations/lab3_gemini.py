#!/usr/bin/env python3
"""
Lab 3 - LinkedIn Chatbot using Google Gemini
This version uses Google's Gemini API instead of OpenAI.
"""

import os
from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader
import gradio as gr

# Load environment variables
load_dotenv(override=True)

# Setup Google Gemini client
gemini = OpenAI(
    api_key=os.getenv("GOOGLE_API_KEY"), 
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

def main():
    print("=== Lab 3: LinkedIn Chatbot with Gemini ===")
    print()
    
    # Read the PDF
    print("📖 Reading PDF file...")
    try:
        reader = PdfReader("1_foundations/me/Profile.pdf")
        linkedin = ""
        for page in reader.pages:
            text = page.extract_text()
            if text:
                linkedin += text
        print(f"✅ PDF read successfully! Length: {len(linkedin)} characters")
        print()
        
    except Exception as e:
        print(f"❌ Error reading PDF: {e}")
        return
    
    # Read summary
    print("📝 Reading summary file...")
    try:
        with open("1_foundations/me/summary.txt", "r", encoding="utf-8") as f:
            summary = f.read()
        print(f"✅ Summary read successfully! Length: {len(summary)} characters")
        print()
        
    except Exception as e:
        print(f"❌ Error reading summary: {e}")
        return
    
    # Set name
    name = "Joseph Diener"  # Update this to your name
    
    # Create system prompt
    system_prompt = f"You are acting as {name}. You are answering questions on {name}'s website, \
particularly questions related to {name}'s career, background, skills and experience. \
Your responsibility is to represent {name} for interactions on the website as faithfully as possible. \
You are given a summary of {name}'s background and LinkedIn profile which you can use to answer questions. \
Be professional and engaging, as if talking to a potential client or future employer who came across the website. \
If you don't know the answer, say so."

    system_prompt += f"\n\n## Summary:\n{summary}\n\n## LinkedIn Profile:\n{linkedin}\n\n"
    system_prompt += f"With this context, please chat with the user, always staying in character as {name}."
    
    # Chat function using Gemini
    def chat(message, history):
        messages = [{"role": "system", "content": system_prompt}] + history + [{"role": "user", "content": message}]
        try:
            response = gemini.chat.completions.create(
                model="gemini-2.0-flash", 
                messages=messages
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {e}"
    
    # Launch the interface
    print("🚀 Starting chat interface...")
    print("Open your browser to the URL that appears below!")
    print("You can ask questions about the person's background, experience, skills, etc.")
    print()
    
    gr.ChatInterface(chat, type="messages").launch()

if __name__ == "__main__":
    main() 
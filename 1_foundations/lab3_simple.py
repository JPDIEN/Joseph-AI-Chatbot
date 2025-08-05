#!/usr/bin/env python3
"""
Simple version of Lab 3 - LinkedIn Chatbot
This script does the same thing as the notebook but runs directly.
"""

from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader
import gradio as gr

# Load environment variables
load_dotenv(override=True)
openai = OpenAI()

# Read the PDF
print("Reading PDF...")
reader = PdfReader("1_foundations/me/Profile.pdf")
linkedin = ""
for page in reader.pages:
    text = page.extract_text()
    if text:
        linkedin += text
print(f"PDF read successfully! Length: {len(linkedin)} characters")

# Read summary
print("Reading summary...")
with open("1_foundations/me/summary.txt", "r", encoding="utf-8") as f:
    summary = f.read()
print("Summary read successfully!")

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

# Chat function
def chat(message, history):
    messages = [{"role": "system", "content": system_prompt}] + history + [{"role": "user", "content": message}]
    response = openai.chat.completions.create(model="gpt-4o-mini", messages=messages)
    return response.choices[0].message.content

# Launch the interface
print("Starting chat interface...")
print("Open your browser to the URL that appears below!")
gr.ChatInterface(chat, type="messages").launch() 
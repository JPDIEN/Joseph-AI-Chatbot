# Joseph AI Bot 🤖

A LinkedIn-powered AI chatbot that represents Joseph Diener using his professional background and experience.

## 🚀 Features

- **LinkedIn Integration**: Uses real LinkedIn profile data for authentic responses
- **Gemini AI**: Powered by Google's Gemini API for intelligent conversations
- **Professional Persona**: Maintains professional tone for business interactions
- **Multiple Interfaces**: Web UI, terminal, and Jupyter notebook versions

## 📁 Project Structure

```
1_foundations/
├── 3_lab3.ipynb          # Main Jupyter notebook
├── lab3_gemini.py        # Standalone Gemini version
├── lab3_terminal.py      # Command-line demo
└── me/
    ├── Profile.pdf       # LinkedIn profile data
    └── summary.txt       # Additional context
```

## 🛠️ Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/JPDIEN/Joseph-AI-Chatbot.git
   cd Joseph-AI-Chatbot
   ```

2. **Install dependencies**:
   ```bash
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Set up your Google API key**:
   ```bash
   export GOOGLE_API_KEY="your-api-key-here"
   ```

4. **Run the chatbot**:
   ```bash
   python 1_foundations/lab3_gemini.py
   ```

## 💬 Usage

### Web Interface
Run the Gemini version to get a web chat interface:
```bash
python 1_foundations/lab3_gemini.py
```
Then open your browser to the URL shown in the terminal.

### Terminal Demo
For a simple command-line demo:
```bash
python 1_foundations/lab3_terminal.py
```

### Jupyter Notebook
Open `1_foundations/3_lab3.ipynb` in Jupyter for the full interactive experience.

## 🤖 What Joseph AI Bot Can Do

- Answer questions about Joseph's background and experience
- Discuss his education at Notre Dame
- Talk about his certifications and awards
- Provide professional networking responses
- Share contact information appropriately

## 🔧 Technical Details

- **AI Model**: Google Gemini 2.0 Flash
- **PDF Processing**: PyPDF for LinkedIn data extraction
- **Web Interface**: Gradio for easy deployment
- **Language**: Python 3.12+

## 📝 License

This project is open source and available under the MIT License.

---

**Created by**: Joseph Diener  
**GitHub**: [JPDIEN](https://github.com/JPDIEN)  
**LinkedIn**: [josephpdiener](https://www.linkedin.com/in/josephpdiener) 
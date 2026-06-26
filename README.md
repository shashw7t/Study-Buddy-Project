# 🎓 AI-Powered Study Buddy

An intelligent study assistant that helps students understand complex concepts, summarize notes, generate quizzes, and create flashcards — all powered by **Google Gemini AI**.

---

## 📋 Problem Statement

Students often struggle to understand complex concepts while studying. Searching online usually gives long or irrelevant answers, and teachers are not always available. **Study Buddy** solves this by providing an AI-powered assistant that delivers clear, structured, and exam-focused study material instantly.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **📖 Explain Topic** | Enter any topic and get a structured explanation with definition, simple explanation, real-world examples, key points, and exam tips. |
| **📝 Notes Summarizer** | Upload a PDF or paste notes to get concise summaries, key concepts, important formulae, and revision notes. |
| **🧠 Quiz Generator** | Generate 10 MCQs on any topic with four options, correct answers, and explanations. Supports Easy/Medium/Hard difficulty. |
| **🃏 Flashcard Generator** | Create interactive study flashcards with questions and answers. Click to reveal answers. |

All features include **download** support so you can save generated study material.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|-----------|---------|
| **Python** | Core programming language |
| **Streamlit** | Web application framework |
| **Google Gemini API** | Generative AI for content generation |
| **PyPDF2** | PDF text extraction |
| **python-dotenv** | Environment variable management |

---

## 📁 Folder Structure

```
Study Buddy/
├── .env.example            # Environment variable template
├── .gitignore              # Git ignore rules
├── .streamlit/
│   └── config.toml         # Streamlit theme configuration
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── app.py                  # Home page (landing page)
├── gemini_helper.py        # Reusable Gemini API helper
├── pdf_helper.py           # PDF text extraction helper
├── styles/
│   └── main.css            # Custom CSS for modern UI
└── pages/
    ├── 1_📖_Explain_Topic.py
    ├── 2_📝_Notes_Summarizer.py
    ├── 3_🧠_Quiz_Generator.py
    └── 4_🃏_Flashcards.py
```

---

## 🚀 Installation

### Prerequisites

- Python 3.9 or higher
- A Google Gemini API key ([Get one here](https://aistudio.google.com/app/apikey))

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/study-buddy.git
   cd study-buddy
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate        # Linux/Mac
   venv\Scripts\activate           # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Open `.env` and replace `your_gemini_api_key_here` with your actual Gemini API key.

---

## ▶️ How to Run

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## 🔐 Environment Variables

| Variable | Description |
|----------|-------------|
| `GEMINI_API_KEY` | Your Google Gemini API key |

Create a `.env` file in the project root (see `.env.example` for the template).

> ⚠️ **Never commit your `.env` file to version control.** It is already included in `.gitignore`.

---

## 🔮 Future Scope

- 📊 Study progress tracking and analytics
- 🗂️ Save and organize generated study materials
- 🌐 Multi-language support for explanations
- 📱 Mobile-responsive improvements
- 🎨 Additional themes (light mode)
- 📚 Support for more file formats (DOCX, PPTX)
- 🤝 Collaborative study sessions

---

## 📜 License

This project is created for educational purposes as part of a college internship project.

---

*Built with ❤️ using Streamlit & Google Gemini AI*

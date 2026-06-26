# AI Study Buddy

AI Study Buddy is a Streamlit-based web application that uses the Google Gemini API to help students understand complex topics, summarize study notes, generate quizzes, and create flashcards. The application is designed to provide quick and structured study assistance through an easy-to-use interface.

---

## Features

* 📖 **Explain Topic** – Generate simple and structured explanations for any study topic.
* 📝 **Notes Summarizer** – Upload a PDF or paste study notes to generate concise summaries and key concepts.
* 🧠 **Quiz Generator** – Create multiple-choice questions for self-assessment.
* 🃏 **Flashcard Generator** – Generate question-and-answer flashcards for quick revision.
* 🤖 **AI-Powered Learning** – Uses Google Gemini AI to generate educational content.

---

## Technologies Used

* Python
* Streamlit
* Google Gemini API
* PyPDF2
* python-dotenv

---

## Project Structure

```text
Study-Buddy-Project/
│
├── app.py
├── gemini_helper.py
├── pdf_helper.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
├── pages/
│   ├── 1_📖_Explain_Topic.py
│   ├── 2_📝_Notes_Summarizer.py
│   ├── 3_🧠_Quiz_Generator.py
│   └── 4_🃏_Flashcards.py
│
└── styles/
    └── main.css
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/shashw7t/Study-Buddy-Project.git
```

Move into the project directory:

```bash
cd Study-Buddy-Project
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## Future Improvements

* Support additional document formats such as DOCX and PPTX
* Export generated notes and quizzes
* Save previous study sessions
* Multi-language support
* User authentication

---

## Author

Developed as part of the IBM SkillsBuild AI Internship Project.



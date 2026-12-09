# simple_word_to_pdf_converter
word to pdf converter using AI and libreoffice
# Word-to-PDF AI Agent

## Project Overview
Word-to-PDF AI Agent is a Python-based application designed to convert Microsoft Word documents (.docx) into PDF files.

The application uses Python and LibreOffice to automate document conversion and provides a simple interface through FastAPI.

## Features
- Upload Word documents (.docx).
- Convert Word documents into PDF format.
- Automated document conversion using LibreOffice.
- Download the converted PDF file.
- REST API integration using FastAPI.

## Technologies Used
- Python
- FastAPI
- Uvicorn
- LibreOffice
- Jinja2
- HTML and CSS

## Project Structure
```text
wordtopdf_Ai_agent/
│
├── main.py
├── word_reader.py
├── templates/
├── static/
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository
```bash
git clone https://github.com/nagasaisivasatyasri/simple_word_to_pdf_converter.git
```

### 2. Navigate to the project directory
```bash
cd simple_word_to_pdf_converter
```

### 3. Create a virtual environment
```bash
python -m venv venv
```

### 4. Activate the virtual environment
Windows:
```bash
venv\Scripts\activate
```

### 5. Install dependencies
```bash
pip install -r requirements.txt
```

### 6. Run the application
```bash
uvicorn main:app --reload
```

### 7. Open the application
```text
http://127.0.0.1:8000
```

## Future Enhancements
- AI-powered document analysis.
- Support for simple document formats.
- Batch document conversion.
- Improved error handling and validation.
- Everything done by chatgpt

## Author
Satya Sri

## License
This project is created for learning and portfolio purposes.
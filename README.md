# 🧠 QuizMaster — Flask Online Quiz App

A clean, interactive online quiz app built with **Python + Flask**. Features 10 questions across Science, Geography, History, Math, and Culture categories.

## 🚀 Features
- 10 multiple-choice questions across 5 categories
- Live score tracking during the quiz
- Progress bar per question
- Detailed answer review at the end
- Grade and percentage scoring
- Responsive design (mobile-friendly)

## 📁 Project Structure
```
quiz_app/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── templates/
│   ├── index.html          # Home / Start page
│   ├── quiz.html           # Question page
│   └── result.html         # Results page
└── static/
    ├── css/
    │   └── style.css       # All styles
    └── js/
        └── main.js         # UI interactions
```

## ⚙️ Setup & Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/YOUR_USERNAME/quiz_app.git
cd quiz_app
```

**2. Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the app**
```bash
python app.py
```

**5. Open in browser**
```
http://127.0.0.1:5000
```

## 🛠 Tech Stack
- **Backend**: Python 3, Flask
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Sessions**: Flask server-side sessions

## 📜 License
MIT License — free to use and modify.
# 🧠 MindScan – AI-Based Mental Health Monitoring System

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![BERT](https://img.shields.io/badge/Model-BERT%2FDistilBERT-orange)
![License](https://img.shields.io/badge/License-MIT-purple)

> A Final Year B.Voc AI&DS Project — Anjuman-I-Islam's Abdul Razzak Kalsekar Polytechnic, New Panvel

---

## 📌 About

**MindScan** is a full-stack AI web application that analyzes user-submitted text and classifies the person's emotional/mental health state into one of four categories:

| Category | Description |
|---|---|
| ✅ Normal | No significant distress detected |
| 💛 Mild Anxiety | Some signs of stress or worry |
| 🟠 Moderate Depression | Signs of emotional low mood |
| 🚨 Severe Distress | High risk — immediate help recommended |

The system uses a **pre-trained DistilBERT emotion model** from Hugging Face and a **keyword-based safety layer** to ensure high-risk cases are always detected.

---

## 🚀 Features

- 🤖 **AI-Powered** — DistilBERT emotion classification model
- 📊 **Score Breakdown** — Shows confidence % for all 4 categories
- 🚨 **3-Level Alert System** — GREEN / AMBER / RED alerts with helpline numbers
- 🗄️ **History Tracking** — SQLite database stores all analyses
- 🎨 **Beautiful UI** — Responsive Bootstrap 5 web interface
- 🔒 **Privacy-First** — No personal data stored

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.10, Flask 3.0 |
| AI Model | DistilBERT (Hugging Face Transformers) |
| NLP | Transformers, Regex |
| Database | SQLite |
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript |

---

## ⚙️ Setup & Run

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/mental-health-monitoring.git
cd mental-health-monitoring
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

### 5. Open in Browser
```
http://127.0.0.1:5000
```

> ⚠️ First run will download the AI model (~250 MB). This is a one-time download.

---

## 📁 Project Structure

```
mental-health-monitoring/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── modules/
│   ├── __init__.py
│   ├── preprocessor.py     # Text cleaning & preprocessing
│   ├── classifier.py       # AI emotion classification
│   ├── alert.py            # Alert level generator
│   └── database.py         # SQLite database operations
├── templates/
│   ├── index.html          # Home page
│   └── history.html        # Analysis history page
├── static/
│   ├── css/style.css       # Custom styles
│   └── js/main.js          # Frontend JavaScript
└── instance/
    └── mental_health.db    # SQLite database (auto-created)
```

---

## 📸 Screenshots

| Home Page | Result Modal | History Page |
|---|---|---|
| ![Home](screenshots/home.png) | ![Result](screenshots/result.png) | ![History](screenshots/history.png) |

---

## 🧠 How It Works

1. **User submits text** through the web interface
2. **Text is preprocessed** — URLs, special characters removed
3. **DistilBERT model** classifies the text into emotion categories
4. **Emotions are mapped** to mental health categories (Normal/Mild/Moderate/Severe)
5. **Alert system** checks severity and provides recommendations + helplines
6. **Result is saved** to SQLite database for history tracking

---

## 🆘 Mental Health Helplines (India)

| Helpline | Number | Hours |
|---|---|---|
| iCall | 9152987821 | Mon-Sat 8am-10pm |
| Vandrevala Foundation | 1860-2662-345 | 24/7 |
| NIMHANS | 080-46110007 | 24/7 |

---

## ⚠️ Disclaimer

MindScan is a **screening tool only** and is **not** a substitute for professional mental health diagnosis or treatment. If you or someone you know is in crisis, please contact a mental health professional immediately.

---

## 👨‍💻 Developed By

**[Shaikh Mihammed Junaid Nayeem Sharif]**  
B.Voc in AI & Data Science — Final Year  
Anjuman-I-Islam's Abdul Razzak Kalsekar Polytechnic, New Panvel  
Under the guidance of **Mr. Ali Karim**

---

## 📄 License

MIT License — Free to use for educational purposes.

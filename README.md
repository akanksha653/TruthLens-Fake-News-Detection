# 🔍 TruthLens – AI-Powered Fake News Detection System

<p align="center">
  <strong>Think Before You Trust. Verify Before You Share.</strong>
</p>

<p align="center">
  A Django-based Fake News Detection System that uses Machine Learning and Natural Language Processing (NLP) to analyze news content and identify potentially misleading information.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Django-Web%20Framework-green?logo=django" />
  <img src="https://img.shields.io/badge/Machine%20Learning-NLP-orange" />
  <img src="https://img.shields.io/badge/Database-SQLite-lightgrey?logo=sqlite" />
  <img src="https://img.shields.io/badge/Status-Under%20Development-yellow" />
</p>

---

## 📌 Table of Contents

- [About the Project](#-about-the-project)
- [Problem Statement](#-problem-statement)
- [Project Objectives](#-project-objectives)
- [Key Features](#-key-features)
- [How It Works](#-how-it-works)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Dataset](#-dataset)
- [Installation and Setup](#-installation-and-setup)
- [How to Use](#-how-to-use)
- [Screenshots](#-screenshots)
- [Future Enhancements](#-future-enhancements)
- [Limitations](#-limitations)
- [Author](#-author)

---

## 📖 About the Project

**TruthLens** is a web-based Fake News Detection System developed using Python, Django, Machine Learning, and Natural Language Processing.

The main purpose of this project is to help users analyze news articles and identify whether their content is predicted to be REAL or FAKE by a trained machine learning model.

Users can submit news content through an interactive web interface and receive a prediction along with confidence information.

TruthLens also provides user authentication and prediction history functionality, allowing registered users to manage and review their previous predictions.

The project combines machine learning with a user-friendly web application to demonstrate how AI techniques can be applied to the problem of misinformation detection.

## 🚨 Problem Statement

The rapid growth of social media and digital news platforms has made information sharing easier than ever. However, it has also increased the spread of misleading and fabricated news.

Manually verifying every news article can be time-consuming.

TruthLens aims to provide an automated approach to analyzing news text using machine learning techniques.

## 🎯 Project Objectives

- Develop a web-based fake news detection application.
- Apply Machine Learning and NLP techniques to news classification.
- Analyze user-provided news content.
- Predict whether submitted news is REAL or FAKE.
- Display prediction confidence information.
- Maintain individual user prediction history.
- Provide a simple and interactive user experience.

## ✨ Key Features

| Feature | Description |
|---|---|
| 📰 News Detection | Analyze submitted news content. |
| 🤖 ML-Based Prediction | Use a trained machine learning pipeline. |
| 📊 Confidence Analysis | Display prediction confidence and probability information. |
| 🔐 User Authentication | Registration, login and logout functionality. |
| 📚 Prediction History | Save and review previous predictions. |
| 🔎 History Management | Search and filter previous predictions. |
| 📄 Prediction Details | View individual prediction information. |
| 👤 User Profile | Access user profile information. |
| 📈 Model Evaluation | Dedicated evaluation interface for model performance analysis. |
| 🎨 Interactive UI | Modern and responsive web interface. |

## ⚙️ How It Works

TruthLens follows a machine learning-based text classification workflow.

1. **User Input:** The user enters a news article or text into the application.
2. **Text Preprocessing:** The input is prepared for model analysis.
3. **Feature Extraction:** Text is converted into numerical features using the trained pipeline.
4. **Model Prediction:** The trained machine learning model analyzes the extracted features.
5. **Result Generation:** The system generates a REAL or FAKE prediction.
6. **Confidence Analysis:** Prediction probability information is displayed.
7. **History Storage:** The prediction is stored for the authenticated user.

### System Workflow

```text
        USER
          |
          v
   Enter News Content
          |
          v
    Django Web App
          |
          v
   Text Preprocessing
          |
          v
    Feature Extraction
          |
          v
   Trained ML Pipeline
          |
          v
    Model Prediction
          |
          v
    REAL / FAKE Result
          |
          v
   Confidence Analysis
          |
          v
   Save Prediction History
          |
          v
     Display Result
```

## 🛠️ Technology Stack

### Backend
- Python
- Django

### Machine Learning
- Machine Learning Classification
- Natural Language Processing (NLP)
- Scikit-learn
- Pandas
- NumPy
- Joblib

### Frontend
- HTML5
- CSS3
- JavaScript
- Bootstrap

### Database
- SQLite

### Development Tools
- Visual Studio Code
- Git
- GitHub
- Python Virtual Environment

## 📁 Project Structure

```text
Fake_News_detection/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── detector/
│   ├── ml/
│   │   ├── dataset/
│   │   │   ├── Fake.csv
│   │   │   ├── True.csv
│   │   │   └── processed_news.csv
│   │   │
│   │   └── model/
│   │       └── fake_news_pipeline.joblib
│   │
│   ├── templates/
│   │   └── detector/
│   │       ├── home.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── dashboard.html
│   │       ├── history.html
│   │       ├── history_detail.html
│   │       ├── prediction.html
│   │       ├── evaluation.html
│   │       └── profile.html
│   │
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   └── admin.py
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: This is a representative structure. Some local development files and configuration files may differ.*

## 📊 Dataset

TruthLens uses news datasets containing real and fake news articles for training and evaluation.

The project dataset includes:

- **Fake.csv** – Fake news articles.
- **True.csv** – Real news articles.
- **processed_news.csv** – Processed news data used during model development and evaluation.

The dataset is used to train and evaluate the machine learning pipeline.

**Important:** Model performance depends on dataset quality, class balance, preprocessing, and the evaluation methodology.

## 🚀 Installation and Setup

Follow these steps to run TruthLens on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/akanksha653/TruthLens-Fake-News-Detection.git
```

### 2. Navigate to the Project Directory

```bash
cd TruthLens-Fake-News-Detection
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

### 8. Open the Application

Visit the following URL in your browser:

```text
http://127.0.0.1:8000/
```

**Note:** The trained model file must be available at the configured model path. Dataset files may need to be downloaded separately if they are not included in the repository.

## 💻 How to Use

1. Open the TruthLens web application.
2. Register a new account.
3. Log in using your credentials.
4. Navigate to the news detection interface.
5. Enter the news article or text.
6. Submit the content for analysis.
7. View the predicted result and confidence information.
8. Visit the dashboard or history section to review previous predictions.

## 📸 Screenshots

Screenshots of the application can be added here to demonstrate its interface and functionality.

| Application Page | Screenshot |
|---|---|
| Home Page | Add home page screenshot |
| Login Page | Add login screenshot |
| Dashboard | Add dashboard screenshot |
| Prediction Result | Add prediction screenshot |
| Prediction History | Add history screenshot |
| Model Evaluation | Add evaluation screenshot |

To add screenshots, create a `screenshots` folder in your project and upload images to it.

Example:

```markdown
![TruthLens Home Page](screenshots/home.png)
```

## 🔮 Future Enhancements

Some planned improvements for TruthLens include:

- Integrating transformer-based NLP models such as BERT.
- Improving model accuracy and generalization.
- Adding explainable AI to highlight influential words and phrases.
- Introducing source credibility analysis.
- Supporting multilingual news detection.
- Adding real-time news verification through trusted sources.
- Improving model evaluation and testing.
- Deploying the application to a cloud platform.

## ⚠️ Limitations

- Predictions depend on the quality and coverage of training data.
- The model may not correctly classify every news article.
- Confidence scores represent model confidence, not verified factual accuracy.
- New events and emerging misinformation may not be represented in the training dataset.
- TruthLens should be used as an initial screening tool, not as a replacement for professional fact-checking.

## 👩‍💻 Author

**Akanksha Mishra**

BCA Student | Aspiring Data Scientist | Machine Learning Enthusiast

- GitHub: [@akanksha653](https://github.com/akanksha653)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub.

Your support and feedback are appreciated!

---

<p align="center">
  <strong>TruthLens – Think Before You Trust. Verify Before You Share.</strong>
</p>

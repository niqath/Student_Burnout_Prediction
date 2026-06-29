# 🎓 Student Burnout Risk Prediction using Machine Learning

A Machine Learning web application that predicts a student's burnout risk based on academic performance and AI usage habits. The application helps estimate whether a student has **Low**, **Medium**, or **High** burnout risk using classification algorithms and an interactive Streamlit interface.

---

## 📌 Project Overview

Student burnout has become a growing concern due to increasing academic pressure and the widespread use of Generative AI tools. This project analyzes academic and AI-related factors to predict burnout risk using Machine Learning models.

Users can enter student information through a Streamlit web application and instantly receive:

- Burnout Risk Prediction
- Prediction Confidence
- Probability Distribution
- Input Summary

---

## 🚀 Features

- Interactive Streamlit Web Application
- User-friendly input form
- Automatic Feature Engineering
- Burnout Risk Prediction
- Prediction Confidence Score
- Probability Bar Chart
- Input Data Summary
- Responsive Dashboard

---

## 📂 Dataset

**Dataset:** AI Student Impact Dataset

The dataset includes features such as:

- Major Category
- Year of Study
- Pre Semester GPA
- Post Semester GPA
- Weekly GenAI Hours
- Traditional Study Hours
- Primary Use Case
- Prompt Engineering Skill
- Tool Diversity
- Paid Subscription
- AI Dependency
- Institutional Policy
- Anxiety During Exams
- Skill Retention Score

---

## ⚙️ Feature Engineering

Additional features were created to improve model performance:

- GPA Improvement
- Total Study Hours
- AI Usage Ratio
- Performance Category
- High AI Dependency

---

## 🤖 Machine Learning Models Used

The following classification algorithms were trained and evaluated:

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Decision Tree
- Random Forest
- Support Vector Machine (SVM)
- XGBoost
- Gaussian Naive Bayes
- AdaBoost

After comparing the performance of all models, **Logistic Regression** was selected as the final model for deployment.

---

## 📊 Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix
- Classification Report

---

## 🛠️ Tech Stack

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Plotly
- Joblib
- Streamlit

---

## 📁 Project Structure

```
Student_Burnout_Prediction/
│
├── app.py
├── logistic_model.pkl
├── preprocessor.pkl
├── requirements.txt
├── README.md
├── .gitignore
│
├── notebooks/
│   └── Student_Burnout_Prediction.ipynb
│
├── dataset/
│   └── AI_Student_Impact.csv
│
└── images/
    └── screenshot.png
```

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Student_Burnout_Prediction.git
```

Move into the project folder

```bash
cd Student_Burnout_Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
streamlit run app.py
```

## 🌐 Deployment

The project is deployed using:

- Streamlit

## 📈 Future Improvements

- Deep Learning models
- Explainable AI (SHAP)
- Student Recommendation System
- Burnout Prevention Tips
- PDF Report Generation
- User Authentication
- Cloud Database Integration

---

## 👩‍💻 Developer

**Niqath Firdous**

GitHub: https://github.com/niqath

---

## 🙏 Acknowledgements

Special thanks to:

- Innomatics Research Labs
- Trainers and Mentors
- Scikit-learn Community
- Streamlit Team

---

## 📜 License

This project is developed for educational purposes.

MIT License

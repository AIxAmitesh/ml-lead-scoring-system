# 🤖 ML-Based Lead Scoring & Action System

## 📌 Overview

This project demonstrates a simple machine learning system designed for SaaS platforms like KeaBuilder. It improves lead handling by analyzing incoming lead messages, classifying them based on intent, and triggering appropriate actions.

The goal is to apply practical ML concepts in a real-world product scenario without heavy model training.

---

## 🎯 Problem

Funnel platforms receive different types of leads:
- High-intent buyers
- Curious users
- Spam or irrelevant messages

Manually identifying and prioritizing these leads is inefficient and leads to missed opportunities.

---

## 💡 Solution

This system:
- Extracts features from lead messages
- Uses a machine learning model to classify leads into:
  - High (strong buying intent)
  - Medium (interested but not urgent)
  - Low (spam or irrelevant)
- Triggers actions based on prediction

---

## ⚙️ System Flow

Lead Message → Feature Extraction → ML Model → Prediction → Action

---

## 🧠 ML Approach

### Feature Engineering

The system extracts simple, interpretable features:

- Message length  
- Presence of keywords like "price", "buy", "demo"  
- Urgency indicators like "urgent"  
- Spam indicators like "click", "earn", "money"  

---

### Model Used

- Logistic Regression (scikit-learn)

Reason:
- Lightweight and fast  
- Works well for small datasets  
- Easy to understand and explain  

---

## 📥 Sample Input

"I want pricing urgently"

---

## 📤 Sample Output

Prediction: High  
Action: Immediate sales follow-up  

---

## 🤖 Automation Logic

- High → Immediate sales response  
- Medium → Add to nurture campaign  
- Low → Mark as spam / ignore  

---

## 🛠️ Tech Stack

- Python  
- pandas  
- scikit-learn  

---

## 📁 Project Structure

ml-lead-scoring/
│── main.py  
│── utils.py  
│── data.csv  
│── requirements.txt  
│── README.md  

---

## ▶️ How to Run

1. Create virtual environment:
python3 -m venv venv  
source venv/bin/activate  

2. Install dependencies:
pip install -r requirements.txt  

3. Run the project:
python main.py  

---

## ⚖️ Key Decisions & Trade-offs

### Why ML instead of LLM?
- Faster and cheaper  
- More controllable  
- Easier to integrate into backend systems  

### Trade-offs:
- Less flexible than LLMs  
- Requires manual feature design  

---

## 🚀 Future Improvements

- Expand dataset for better accuracy  
- Use NLP techniques (TF-IDF, embeddings)  
- Integrate with CRM systems  
- Combine with LLM for hybrid system  
- Deploy as an API  

---

## 🎥 Demo

video link : https://www.loom.com/share/2b04bcdc7e954f4e830f4fa520db6697

A Loom video explains:
- System design  
- Feature engineering               
- Model choice  
- Trade-offs  

---

## ✅ Conclusion

This project shows how simple machine learning techniques can be applied to real-world SaaS workflows to automate lead prioritization and improve efficiency.
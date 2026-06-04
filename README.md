# 🎣 Phishing Email Detection Model

> ML model that detects phishing emails with **97.97% accuracy** using Random Forest + TF-IDF on 164,000+ real emails.

---

## 📊 Results

| Metric | Score |
|--------|-------|
| Accuracy | **97.97%** |
| Training emails | 164,000+ |
| Datasets used | 7 |
| False Negative Rate | 3.17% |

**Confusion Matrix:**
```
                Predicted Safe    Predicted Phishing
Actual Safe         15715               123
Actual Phishing      544              16609
```

---

## 🧠 How It Works

1. **Data Collection** → Combined 7 real-world email datasets (164,000+ emails)
2. **Preprocessing** → Cleaned text, removed HTML tags, lowercased, removed special characters
3. **Feature Extraction** → TF-IDF Vectorizer (converts text to numerical weights)
4. **Model** → Random Forest Classifier with stratified 80/20 train-test split
5. **Evaluation** → Accuracy score + Confusion Matrix

---

## 📁 Datasets Used

| Dataset | Emails | Source |
|---------|--------|--------|
| phishing_email.csv | 82,486 | Kaggle |
| CEAS_08.csv | 39,154 | Kaggle |
| Enron.csv | 29,767 | Kaggle |
| Ling.csv | 2,859 | Kaggle |
| Nazario.csv | 1,565 | Kaggle |
| Nigerian_Fraud.csv | 3,332 | Kaggle |
| SpamAssasin.csv | 5,809 | Kaggle |

---

## 🛠️ Tech Stack

- **Python** — Core language
- **Scikit-learn** — ML model (Random Forest, TF-IDF, train_test_split)
- **Pandas** — Data loading and preprocessing
- **Re** — Text cleaning with regex

---

## 🚀 How to Run

```bash
# Clone the repo
git clone https://github.com/AjayAnandan07/Phishing-Email-Detection-Model.git
cd Phishing-Email-Detection-Model

# Install dependencies
pip install -r requirements.txt

# Prepare and clean the dataset
python prepare_data.py

# Train the model
python train_model.py
```

---

## 📦 Requirements

```
pandas
scikit-learn
```

---

## 📈 Why Random Forest?

Random Forest was chosen over simpler models because:
- Handles high-dimensional TF-IDF feature space well
- More robust against overfitting than single decision trees
- Better at capturing complex patterns in email text
- Produces reliable probability scores for classification

---

## ⚠️ Note

Datasets are not included in this repo due to file size limits.
Download them from [Kaggle](https://www.kaggle.com/) and place them in a `dataframes/` folder.

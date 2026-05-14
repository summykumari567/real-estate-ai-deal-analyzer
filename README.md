# 🏠 Real Estate AI Deal Analyzer

An AI-powered real estate investment analysis application built using Python and Streamlit.

This project helps investors analyze property deals by calculating monthly cashflow, estimating renovation costs from uploaded property images, and generating investment scores based on profitability.

---

# 🚀 Features

- 📊 Property investment analysis
- 💰 Monthly cashflow calculation
- 🛠 Renovation cost estimation using images
- 📈 Investment deal scoring system
- 🖥 Interactive Streamlit dashboard
- 📂 CSV property data support

---

# 🛠 Tech Stack

- Python
- Streamlit
- Pandas
- Pillow

---

# 📁 Project Structure

```bash
real-estate-ai-deal-analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── properties.csv
│
└── utils/
    ├── cashflow.py
    ├── renovation.py
    └── scoring.py
```

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/summykumari567/real-estate-ai-deal-analyzer.git
```

---

## 2️⃣ Open the Project Folder

```bash
cd real-estate-ai-deal-analyzer
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

After running the command, the application will open automatically in your browser.

---

# 📌 How It Works

1. Upload a property image
2. Enter:
   - Property Price
   - Expected Monthly Rent
   - Monthly Expenses
3. Click **Analyze Deal**
4. The system will:
   - Estimate renovation cost
   - Calculate monthly cashflow
   - Generate investment score
   - Show investment recommendation

---

# 📊 Example

| Input | Value |
|---|---|
| Property Price | $150000 |
| Monthly Rent | $2500 |
| Monthly Expenses | $900 |

## ✅ Output

- Monthly Cashflow: **$1600**
- Deal Score: **80/100**
- Recommendation: **Excellent Investment Opportunity**

---

# 📦 Requirements

```txt
streamlit
pandas
pillow
```

---

# 🔮 Future Improvements

- Zillow API integration
- AI-based property image analysis
- Mortgage calculator
- Property comparison dashboard
- Real-time market trend prediction

---

# 👤 Author

**Summy**

---

# ⭐ GitHub

If you like this project, give it a ⭐ on GitHub.
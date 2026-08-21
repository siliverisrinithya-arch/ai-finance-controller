# 🤖 Autonomous AI Finance Controller

An AI-powered financial analysis dashboard that helps users track revenue and expenses, analyze financial performance, and generate actionable insights from financial data.

## 📌 Features

* 📊 **Financial Dashboard** — View key financial metrics such as revenue, expenses, and profit.
* 📁 **CSV Data Upload** — Upload financial records through a CSV file.
* 💰 **Expense & Revenue Analysis** — Analyze financial transactions and identify spending patterns.
* 🏷️ **Expense Classification** — Organize financial data based on categories.
* 📈 **Financial Visualizations** — View charts and trends to understand financial performance.
* 🤖 **AI-Powered Insights** — Generate useful financial recommendations from the uploaded data.
* 📋 **Financial Summary** — Get a concise overview of the organization's financial health.

## 🛠️ Tech Stack

* Python
* Streamlit
* Pandas
* Plotly
* AI / LLM APIs
* Git & GitHub

## 🚀 Getting Started

### Prerequisites

Make sure you have:

* Python 3.10 or higher
* Git
* Internet connection

### 1. Clone the Repository

```bash
git clone https://github.com/siliverisrinithya-arch/ai-finance-controller.git
cd ai-finance-controller
```

### 2. Create a Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## 📁 Project Structure

```text
ai-finance-controller/
│
├── app.py
├── requirements.txt
├── README.md
├── financial_data.csv
└── .gitignore
```

## 📊 Input Data Format

The application accepts financial data through a CSV file.

Example:

| Date       | Revenue | Expense | Category   |
| ---------- | ------: | ------: | ---------- |
| 2026-01-01 |  100000 |   25000 | Marketing  |
| 2026-02-01 |  120000 |   30000 | Technology |
| 2026-03-01 |   90000 |   18000 | Operations |

### Required Columns

* `Date` — Transaction or reporting date
* `Revenue` — Revenue amount
* `Expense` — Expense amount
* `Category` — Expense or business category

## 🎯 Project Goal

The goal of this project is to demonstrate how AI and data analytics can be used to support financial monitoring, reporting, and decision-making.

## 🔮 Future Improvements

* Automated financial forecasting
* Budget optimization
* Anomaly and fraud detection
* Natural-language financial queries
* Automated monthly financial reports
* Cloud deployment
* Multi-user support

## 📄 License

This project is licensed under the MIT License.

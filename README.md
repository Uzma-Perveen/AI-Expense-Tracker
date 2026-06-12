# 💰 AI Expense Tracker

A smart, console-based Python application to record, manage, analyze, and monitor daily expenses — built using Core Python concepts only.

---

## 📌 About the Project

In today's digital world, managing personal expenses is one of the most important skills for students, professionals, and businesses. Many people spend money daily but fail to properly track where their money is going.

This project solves that problem by developing a **smart console-based Python application** called **AI Expense Tracker**. It helps users record, manage, analyze, and monitor their daily expenses using Python core programming concepts.

---

## ✨ Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | **Add Expense** | Enter title, amount, category, and date |
| 2 | **View All Expenses** | Display all records in a clean formatted table |
| 3 | **Total Summary** | Total spending + number of transactions |
| 4 | **Category Analysis** | Breakdown by category with highest/lowest spending |
| 5 | **Search Expense** | Search by title keyword, category, or date |
| 6 | **Delete Expense** | Remove any incorrect or unwanted record |
| 7 | **AI Suggestions** | Smart spending warnings and saving tips |
| 8 | **Set Budget** | Set a monthly budget limit with live tracking |
| 9 | **Export to CSV** | Export all expenses to a `.csv` file |

---

## 🛠️ Technologies Used

- **Language:** Python 3
- **Libraries:** `json`, `csv`, `os`, `datetime` — all built-in, no installation needed
- **Storage:** JSON file (`expenses.json`) for persistent data
- **Interface:** Colored terminal using ANSI escape codes

---

## 📁 Project Structure

```
AI_Expense_Tracker/
│
├── expense_tracker.py     # Main application file
├── expenses.json          # Auto-created when first expense is added
├── budget.json            # Auto-created when budget is set
└── expenses_export.csv    # Auto-created when exported
```

---

## ▶️ How to Run

### Prerequisites
- Python 3 installed on your system
- No external libraries required

### Steps

**1. Clone the repository**
```bash
git clone https://github.com/Uzma-Perveen/AI-Expense-Tracker.git
cd AI-Expense-Tracker
```

**2. Run the application**
```bash
python expense_tracker.py
```

> **Jupyter Users:** Open a Terminal inside Jupyter and run the same command above.

---

## 📖 Usage Guide

Once the app starts, you will see a menu:

```
==================================================
        💰 AI EXPENSE TRACKER 💰
==================================================
  1.  Add New Expense
  2.  View All Expenses
  3.  Total Expense Summary
  4.  Category Analysis
  5.  Search Expense
  6.  Delete Expense
  7.  AI Spending Suggestions
  8.  Set Monthly Budget
  9.  Export to CSV
  0.  Exit
==================================================
```

**Recommended first steps:**
1. Press `8` → Set your monthly budget (e.g., 10000)
2. Press `1` → Add a few expenses
3. Press `4` → See category analysis
4. Press `7` → Get AI spending suggestions

**Available Categories:**
`Food` | `Transport` | `Shopping` | `Health` | `Education` | `Entertainment` | `Bills` | `Other`

---

## 🤖 AI Suggestions Logic

The AI feature analyzes your expenses and provides intelligent feedback:

- 🔴 **High category warning** — alerts if one category exceeds 40% of total spending
- 🍔 **Food check** — warns if food spending exceeds 30%
- 🎮 **Entertainment check** — warns if entertainment exceeds 15%
- 💰 **Savings tip** — suggests saving 50% of remaining budget
- ⚠️ **Budget alert** — warns at 80% usage and alerts when budget is exceeded
- 📈 **Frequency warning** — flags if transaction count is unusually high

---

## 🌟 Bonus Features

- 🎨 **Colored terminal interface** — uses ANSI colors for better readability
- 💰 **Budget limit system** — set monthly budget with live warnings
- 📤 **Export to CSV** — save all records to `expenses_export.csv`
- 📊 **Expense sorting** — categories sorted highest to lowest in analysis
- 📈 **Visual bar chart** — simple ASCII bar chart in category analysis

---

## 👩‍💻 Author

**Uzma Perveen**

- GitHub: [@Uzma-Perveen](https://github.com/Uzma-Perveen)

---

## 📄 License

This project is open source and available for educational purposes.

---

> ⭐ If you found this project helpful, please give it a star on GitHub!

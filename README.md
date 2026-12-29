
# Smart Family Expense

A full-stack household budgeting and expense-tracking web application built with **FastAPI**, **MongoDB**, and a modern **glassmorphism** frontend. Designed around a **40% mandatory savings / 60% spendable budget** rule, it helps families track salaries, daily expenses, and remaining safe-to-spend limits in real time.

## Features
- **40/60 Financial Rule:** Automatically allocates 40% of each member's monthly salary to mandatory savings and 60% to their spendable budget.
- **Multi-Member Tracking:** Create family groups with a unique Join Code, manage members (add, rename, remove), and track expenses per member.
- **Interactive Analytics:** Real-time **Chart.js** visualizations comparing salaries, 40% savings targets, and actual spending across the household.
- **History Archive:** Dedicated history page to review past family transactions and spending logs.
- **Authentication:** Secure user registration and JWT-based login backed by MongoDB Atlas.
- **Glassmorphism UI:** Responsive dark-themed interface with unified styling across login, registration, dashboard, member, and history views.

## Tech Stack
- **Backend:** Python, FastAPI, Uvicorn, Pydantic
- **Database:** MongoDB (MongoDB Atlas / PyMongo)
- **Frontend:** HTML5, CSS3 (Glassmorphism), Vanilla JavaScript, Chart.js
- **Security:** JWT Authentication (`HS256`), environment variable configuration via `.env`

## Project Structure
```text
Smart_Family_Expense/
├── backend/
│   ├── analytics/
│   ├── ml/
│   ├── models/
│   ├── routers/         # auth, expenses, families, income, predictions
│   ├── schemas/
│   ├── services/
│   ├── database.py
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── css/
│   ├── js/
│   ├── dashboard.html
│   ├── history.html
│   ├── index.html
│   ├── member.html
│   └── register.html
├── .gitignore
└── README.md

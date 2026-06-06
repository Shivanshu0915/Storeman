# 🛒 Storeman — Departmental Store Management System

A Python + Tkinter GUI application for managing a departmental store.

---

## 📁 Project Structure

```
Storeman/
├── main.py              ← Run this to start the app
├── requirements.txt
├── setup_db.sql         ← Optional: creates DB + sample products
├── .env.example         ← Copy this to .env and fill your DB password
├── .env                 ← Your credentials (never pushed to GitHub)
├── .gitignore
├── README.md
├── assets/              ← All images used by the UI
└── src/
    ├── config.py        ← Reads DB config from .env
    ├── decide.py        ← Welcome screen
    ├── register.py      ← Customer registration
    ├── login.py         ← Login + main store window
    └── loading.py       ← Loading animation
```

---

## 🚀 Setup

### 1. Install Python
https://www.python.org/downloads/ — tick **"Add Python to PATH"**

### 2. Install MySQL
https://dev.mysql.com/downloads/mysql/ — note your root password (blank is fine)

### 3. Open terminal inside the Storeman folder
Windows: click the address bar of the folder → type `cmd` → Enter

### 4. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 5. Install dependencies
```bash
pip install -r requirements.txt
```

### 6. Create your .env file
```bash
copy .env.example .env
```
Open `.env` in Notepad and set your MySQL password if any:
```
DB_PASS=your_password_here
```
Leave blank if no password.

### 7. (Optional) Load sample products
```bash
mysql -u root -p < setup_db.sql
```

### 8. Run
```bash
python main.py
```

---

## 🔑 Admin Login
| Field | Value |
|-------|-------|
| Username | `elysm` |
| Password | `shiva` |

---

## 🛠️ Tech Stack
Python · Tkinter · Pillow · mysql-connector-python · python-dotenv · MySQL

---
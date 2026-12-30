# Library Book Tracker

FastAPI + SQLAlchemy (ORM) + PyMySQL backend, Bootstrap frontend.

## প্রথমবার
1. MySQL Workbench-এ `backend/create_database.sql` চালান।
2. MySQL-এর password `root` না হলে `database.py`-এর `DATABASE_URL` বদলান।
3. Project ফোল্ডারে:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Web চালাতে
```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```
তারপর `frontend/index.html` খুলুন। API: http://127.0.0.1:8000/docs

## Console menu (job sheet)
```powershell
.\.venv\Scripts\python.exe main.py
```

## ডেটা যেভাবে যায়
frontend → controller → service → repository → MySQL

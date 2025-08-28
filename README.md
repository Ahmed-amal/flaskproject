
# Flask Student Management (Starter)

A minimal Flask + SQLite app to **Add / List / Edit / Delete** students.

## 1) Setup (Windows PowerShell)

```powershell
cd flask-student-manager
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open: http://127.0.0.1:5000

> If `python` doesn't work, try `py -3` instead.

## 2) Setup (Linux/Mac)

```bash
cd flask-student-manager
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Notes
- Database file will be created automatically as `students.db` in the project root.
- Default email must be unique.
- Use the **Add Student** button to create the first record.
```


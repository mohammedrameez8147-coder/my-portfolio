Job Application Tracker (Flask + SQLite)

Features
- Add, edit and delete job applications (company, role, status)
- Search by company or role, and filter by status
- Dashboard with total applications and status-wise counts
- clean_db.py removes records with an empty company name

Setup
1. Install Python 3.9+
2. pip install flask
3. Keep this folder structure:
     app.py
     clean_db.py
     templates/index.html
4. Run:  python app.py
5. Open: http://127.0.0.1:5000

The database (job_tracker.db) is created automatically on first run.

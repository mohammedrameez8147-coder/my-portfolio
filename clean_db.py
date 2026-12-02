import sqlite3

conn = sqlite3.connect("job_tracker.db")
cursor = conn.cursor()

cursor.execute("""
    DELETE FROM applications
    WHERE company IS NULL OR company = ''
""")

conn.commit()

print("Empty records deleted:", cursor.rowcount)

conn.close()
import sqlite3

conn = sqlite3.connect('database.db')
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS crashes (
    id INTEGER PRIMARY KEY,
    condition_type TEXT,
    specific_value TEXT,
    year INTEGER,
    crash_count INTEGER

)
""")

c.execute("""

CREATE TABLE IF NOT EXISTS missions (
    id INTEGER PRIMARY KEY,
    title TEXT,
    mission_text TEXT
)

""")

c.execute("""

CREATE TABLE IF NOT EXISTS personas (
    id INTEGER PRIMARY KEY,
    persona_name TEXT,
    persona_age TEXT,
    persona_gender TEXT,
    persona_race TEXT,
    persona_info TEXT,
    persona_needs TEXT,
    persona_goals TEXT,
    persona_skills TEXT
)

""")

c.execute("""

CREATE TABLE IF NOT EXISTS team_info (
    id INTEGER PRIMARY KEY,
    member_name TEXT,
    member_id TEXT
)

""")

c.execute("""

CREATE TABLE injuries (
    year INTEGER,
    injuries INTEGER,
    fatalities INTEGER,
    accidents INTEGER
)
""")

conn.commit()
conn.close()
print("Database setup complete.")
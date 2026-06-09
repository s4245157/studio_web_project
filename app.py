import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():

    return render_template('index.html')

@app.route('/mission')
def mission():

    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    cursor = c.execute("""
    SELECT title, mission_text
    FROM missions
    LIMIT 1
    """)

    mission_data = cursor.fetchone()

    cursor = c.execute("""
    SELECT persona_name, persona_age, persona_gender, persona_race, persona_info,
           persona_needs, persona_goals, persona_skills
    FROM personas
    LIMIT 1
    """)

    persona_data = cursor.fetchone()

    cursor = c.execute("""
    SELECT member_name, member_id
    FROM team_info
    LIMIT 1
    """)

    team_data = cursor.fetchone()
    conn.close()

    mission = {
        "title": mission_data[0],
        "mission_text": mission_data[1]
    } if mission_data else {"title": "", "mission_text": ""}

    persona = {
        "persona_name": persona_data[0] if persona_data else "",
        "persona_age": persona_data[1] if persona_data else "",
        "persona_gender": persona_data[2] if persona_data else "",
        "persona_race": persona_data[3] if persona_data else "",
        "persona_info": persona_data[4] if persona_data else "",
        "persona_needs": persona_data[5] if persona_data else "",
        "persona_goals": persona_data[6] if persona_data else "",
        "persona_skills": persona_data[7] if persona_data else ""
    }

    team_member = {
        "member_name": team_data[0] if team_data else "",
        "member_id": team_data[1] if team_data else ""
    }

    return render_template('mission.html', mission=mission, persona=persona, team_member=team_member)


@app.route('/conditions')
def conditions():

    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT * FROM crashes")
    crashes = c.fetchall()
    conn.close()



    return render_template(
        'conditions.html',
        crashes = crashes
    )

@app.route('/injuries')
def injuries():

    sort = request.args.get("sort", "accidents")
    year = request.args.get("year")

    allowed_sorts = [
        "accidents",
        "fatalities",
        "injuries"
    ]

    if sort not in allowed_sorts:
        sort = "accidents"

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    if year:

        query = f"""
            SELECT year, injuries, fatalities, accidents
            FROM injuries
            WHERE year = ?
            ORDER BY {sort} DESC
        """

        cursor.execute(query, (year,))

    else:

        query = f"""
            SELECT year, injuries, fatalities, accidents
            FROM injuries
            ORDER BY {sort} DESC
        """

        cursor.execute(query)

    results = cursor.fetchall()
    print(results)
    conn.close()

    return render_template(
        'injuries.html',
        results=results,
        selected_year=year,
        selected_sort=sort
    )

if __name__ == '__main__':
    app.run(debug=True)
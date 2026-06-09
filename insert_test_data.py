import sqlite3

conn = sqlite3.connect('database.db')
c = conn.cursor()
sample = [

    ("Light","Low Light",2018,120),
    ("Light","Low Light",2019,150),
    ("weather","Rain",2020,180),
    ("Road","Wet",2021,200),


]

c.executemany(

    """
    INSERT INTO crashes
    (condition_type,specific_value,year,crash_count)

    VALUES (?,?,?,?)
    """, 
    
    sample

)

c.execute(
    """
    INSERT INTO missions
    (title, mission_text)
    VALUES (?,?)
    """,
    ("Our Mission", "Our mission is to reduce the number of car crashes by providing information about the conditions that lead to crashes. We hope that by raising awareness about these conditions, we can help people make safer choices when they are on the road.")
)

c.execute(
    """
    INSERT INTO personas
    (persona_name, persona_age, persona_gender, persona_race, persona_info, persona_needs, persona_goals, persona_skills)
    VALUES (?,?,?,?,?,?,?,?)
    """,
    ("John", "16", "Male", "Hispanic/Caucasian", "John is a 16-year-old student, currently learning how to drive, located in the Western suburbs of Melbourne. He has almost filled out his logbook but feels very anxious about driving by himself once he reaches his P-Plates. John decides to do some research surrounding the safest driving routes to and from his school, local supermarket, freinds' houses, etc. He also wants to avoid crash-prone areas, and wants to discover how to keep himself and others safe on the road.", "John needs to find out which routes are the safest to drive on, and which conditions are the most dangerous for new drivers. He also needs to find out how to stay safe on the road, and how to avoid crash-prone areas.", "John's goal is to become a safe and responsible driver, and to avoid getting into any car crashes. He also wants to be able to drive confidently and independently once he reaches his P-Plates.", "John has basic driving skills, but he is still learning and gaining experience. He is cautious and wants to make sure he is well-informed about the risks and conditions that can lead to crashes.")
)

c.execute(
    """
    INSERT INTO team_info
    (member_name, member_id)
    VALUES (?,?)
    """,
    ("Joey El Ali", "s4245157")
)

c.execute(
    """
    INSERT INTO injuries
    (year, injuries, fatalities, accidents)
    VALUES (?,?,?,?)
    """,
    (2023, 1250, 210, 3400)
)
c.execute(
    """
    INSERT INTO injuries
    (year, injuries, fatalities, accidents)
    VALUES (?,?,?,?)
    """,
    (2022, 1180, 195, 3200)
)
c.execute(
    """
    INSERT INTO injuries
    (year, injuries, fatalities, accidents)
    VALUES (?,?,?,?)
    """,
    (2021, 1020, 180, 2800)
)
conn.commit()
conn.close()

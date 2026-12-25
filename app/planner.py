HOURS_PER_LEVEL = {   # rough study hours to move up one level
    "Programming (C++/Java/Python)": 40,
    "Data structures": 50,
    "Algorithms": 50,
    "Object-oriented programming": 20,
    "DBMS and SQL": 20,
    "Operating systems": 20,
    "Computer networks": 20,
    "Git": 5,
    "Projects": 40,
}

PREREQUISITES = {
    "Data structures": ["Programming (C++/Java/Python)"],
    "Algorithms": ["Data structures"],
    "Object-oriented programming": ["Programming (C++/Java/Python)"],
    "Projects": ["Programming (C++/Java/Python)", "Git"],
}

def order_gaps(gaps):
    by_name = {g["skill"]: g for g in gaps}
    result, seen = [], set()

    def add(name):
        if name in seen or name not in by_name:
            return
        seen.add(name)
        for earlier in PREREQUISITES.get(name, []):
            add(earlier)
        result.append(by_name[name])

    for g in gaps:
        add(g["skill"])
    return result

def build_roadmap(gaps, daily_hours):
    weekly = daily_hours * 6
    weeks, week, free = [], [], weekly

    for g in order_gaps(gaps):
        hours = (g["need"] - g["have"]) * HOURS_PER_LEVEL.get(g["skill"], 25)
        while hours > 0:
            chunk = min(hours, free)
            week.append((g["skill"], chunk))
            hours = round(hours - chunk, 2)
            free = round(free - chunk, 2)
            if free == 0:
                weeks.append(week)
                week, free = [], weekly

    if week:
        weeks.append(week)
    return weeks
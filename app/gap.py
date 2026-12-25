def find_gaps(required, levels):
    gaps = []
    for skill, (need, importance) in required.items():
        have = levels.get(skill, 0)
        if have < need:
            gaps.append({"skill": skill, "have": have, "need": need,
                         "priority": (need - have) * importance})
    return sorted(gaps, key=lambda g: g["priority"], reverse=True)
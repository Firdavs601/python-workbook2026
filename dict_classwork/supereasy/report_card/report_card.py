def average(grades):
    if not grades:
        return 0.0
    total = 0
    for score in grades.values():
        total += score
    return round(total / len(grades), 1)


def best_student(grades):
    if not grades:
        return None
    
    best_name = None
    best_score = None
    
    for name, score in grades.items():
        if best_name is None or score > best_score or (score == best_score and name < best_name):
            best_name = name
            best_score = score
            
    return best_name

def passed(grades, min_score):
    res = []
    for name, score in grades.items():
        if score >= min_score:
            res.append(name)
    return sorted(res)

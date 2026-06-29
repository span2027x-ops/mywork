def determine_quadrant(urgency, importance):
    if urgency >= 5 and importance >= 5:
        return "Do"
    elif urgency < 5 and importance >= 5:
        return "Schedule"
    elif urgency >= 5 and importance < 5:
        return "Delegate"
    return "Eliminate"
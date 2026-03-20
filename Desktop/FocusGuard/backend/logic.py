def calculate_focus(usage, face_present):
    distracting_apps = ['instagram', 'youtube', 'facebook']
    distraction_time = 0

    for app, time_spent in usage.items():
        if any(d in app.lower() for d in distracting_apps):
            distraction_time += time_spent

    score = 100

    if distraction_time > 10:
        score -= 40

    if not face_present:
        score -= 30

    status = "Focused" if score >= 60 else "Distracted"

    return score, status
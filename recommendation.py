def get_recommendation(condition):
    recs = {
        "Normal": "You seem to be in good mental health. Keep maintaining your lifestyle!",
        "Anxiety": "Consider relaxation techniques, meditation, and talking to a counselor.",
        "Depression": "Reach out to a mental health professional, maintain a routine, and engage in physical activity."
    }
    return recs.get(condition, "No recommendation available.")

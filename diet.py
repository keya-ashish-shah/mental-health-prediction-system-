def get_diet_recommendation(condition):
    diets = {
        "Normal": [
            "Maintain a balanced vegetarian diet with fruits and vegetables.",
            "Stay hydrated and avoid skipping meals.",
            "Continue moderate exercise for energy balance."
        ],
        "Anxiety": [
            "Include magnesium-rich foods (spinach, almonds, dark chocolate).",
            "Avoid caffeine and sugar.",
            "Try calming teas like chamomile or tulsi."
        ],
        "Depression": [
            "Include omega-3 sources like walnuts and flaxseeds.",
            "Eat whole grains and colorful vegetables.",
            "Avoid processed food and alcohol."
        ]
    }
    return diets.get(condition, ["No diet recommendation available."])

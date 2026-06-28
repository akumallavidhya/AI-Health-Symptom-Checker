import numpy as np

from symptom_checker import predict_disease
from visualizations import generate_visualizations
from report_generator import generate_report


def get_suggestion(disease):

    suggestions = {

        "Flu":
        "Drink plenty of fluids and get adequate rest.",

        "Common Cold":
        "Stay hydrated and take sufficient rest.",

        "Migraine":
        "Reduce stress and avoid bright lights.",

        "COVID-19":
        "Consult a healthcare professional immediately.",

        "Allergy":
        "Avoid allergens and seek medical advice.",

        "Food Poisoning":
        "Stay hydrated and eat light meals.",

        "Dengue":
        "Consult a doctor and increase fluid intake.",

        "Malaria":
        "Seek immediate medical attention.",

        "Typhoid":
        "Consult a doctor and complete medication.",

        "Sinusitis":
        "Use steam inhalation and consult a doctor."
    }

    return suggestions.get(
        disease,
        "Please consult a healthcare professional."
    )


def main():

    print("=" * 50)
    print("AI HEALTH SYMPTOM CHECKER")
    print("=" * 50)

    symptoms_list = [
        "Fever",
        "Cough",
        "Headache",
        "Fatigue",
        "Sore_Throat",
        "Body_Pain",
        "Nausea"
    ]

    print("\nEnter 1 for Yes and 0 for No\n")

    user_symptoms = []

    symptom_names = []

    for symptom in symptoms_list:

        value = int(
            input(f"{symptom}: ")
        )

        user_symptoms.append(value)

        if value == 1:
            symptom_names.append(symptom)

    user_symptoms = np.array(user_symptoms)

    print("\nAnalyzing Symptoms...\n")

    disease, confidence = predict_disease(
        user_symptoms
    )

    suggestion = get_suggestion(
        disease
    )

    print(f"Possible Disease : {disease}")
    print(f"Confidence Score : {confidence}%")

    print("\nAI Recommendation:")
    print(suggestion)

    print("\nGenerating Charts...")
    generate_visualizations()

    print("\nGenerating Health Report...")
    generate_report(
        symptom_names,
        disease,
        confidence,
        suggestion
    )

    print("\nAnalysis Completed Successfully.")


if __name__ == "__main__":
    main()
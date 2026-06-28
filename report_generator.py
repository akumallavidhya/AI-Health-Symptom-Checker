from datetime import datetime


def generate_report(
        symptoms,
        disease,
        confidence,
        suggestion):

    report = f"""
=========================================
AI HEALTH SYMPTOM CHECKER REPORT
=========================================

Date: {datetime.now()}

Symptoms:
{', '.join(symptoms)}

Predicted Disease:
{disease}

Confidence Score:
{confidence}%

AI Recommendation:
{suggestion}

=========================================
"""

    with open(
            "health_report.txt",
            "w",
            encoding="utf-8") as file:

        file.write(report)

    print("Health report generated successfully.")
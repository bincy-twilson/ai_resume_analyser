domain_keywords = {
    "Software": [
        "python", "java", "javascript", "react",
        "sql", "docker", "aws", "git",
        "machine learning", "kubernetes",
        "django", "flask"
    ],

    "Finance": [
        "accounting", "taxation", "gst",
        "auditing", "financial analysis",
        "bookkeeping", "tally"
    ],

    "Human Resources": [
        "recruitment", "payroll",
        "employee relations",
        "talent acquisition"
    ],

    "Marketing": [
        "seo", "digital marketing",
        "social media", "branding",
        "google ads"
    ],

    "Healthcare": [
        "patient care", "clinical",
        "diagnosis", "medical",
        "nursing", "hospital"
    ],

    "Education": [
        "teaching", "curriculum",
        "student", "lecturer",
        "professor"
    ]
}


def detect_domain(resume_text):

    text = resume_text.lower()

    domain_scores = {}

    for domain, keywords in domain_keywords.items():

        score = 0

        for keyword in keywords:

            if keyword in text:
                score += 1

        domain_scores[domain] = score

    predicted_domain = max(
        domain_scores,
        key=domain_scores.get
    )

    total_score = sum(domain_scores.values())

    confidence = 0

    if total_score > 0:
        confidence = (
            domain_scores[predicted_domain]
            / total_score
        ) * 100

    return predicted_domain, confidence, domain_scores
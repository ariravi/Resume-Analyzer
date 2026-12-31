LEARNING_RESOURCES = {
    "Python": "Python fundamentals, functions, OOP and file handling",
    "SQL": "SQL queries, joins, grouping and database design",
    "Pandas": "Data cleaning, filtering, grouping and data frames",
    "NumPy": "Arrays, vectorized operations and numerical computing",
    "Machine Learning": "Supervised learning, unsupervised learning and model evaluation",
    "Scikit-learn": "Preprocessing, pipelines, model training and evaluation",
    "Flask": "Routes, templates, forms and REST APIs",
    "Git": "Commits, branches, merging and GitHub workflow",
    "HTML": "Semantic HTML and accessible page structure",
    "CSS": "Responsive layouts, Flexbox and Grid",
    "JavaScript": "DOM, events, asynchronous JavaScript and fetch",
    "Statistics": "Probability, distributions, hypothesis testing and regression",
    "NLP": "Text preprocessing, tokenization, TF-IDF and embeddings",
    "Docker": "Images, containers, Dockerfiles and Compose",
    "AWS": "Core cloud services, IAM and deployment",
    "Linux": "Shell commands, permissions, processes and networking",
    "Power BI": "Data modeling, Power Query and dashboard design",
}

def recommend_learning(missing_skills):
    recommendations = []
    for skill in missing_skills:
        recommendations.append({
            "skill": skill,
            "suggestion": LEARNING_RESOURCES.get(
                skill, f"Learn {skill} fundamentals and complete a small practical project."
            )
        })
    return recommendations

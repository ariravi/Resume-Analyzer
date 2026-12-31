import re

# Extend this dictionary with additional skills relevant to your target market.
SKILL_ALIASES = {
    "Python": ["python"],
    "Java": ["java"],
    "C++": ["c++", "cpp"],
    "SQL": ["sql", "mysql", "postgresql", "postgres"],
    "HTML": ["html", "html5"],
    "CSS": ["css", "css3"],
    "JavaScript": ["javascript", "js"],
    "Flask": ["flask"],
    "Django": ["django"],
    "REST API": ["rest api", "restful api", "api development"],
    "Git": ["git", "github", "gitlab"],
    "OOP": ["oop", "object oriented programming", "object-oriented programming"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "NLP": ["natural language processing", "nlp"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Statistics": ["statistics", "statistical analysis"],
    "Data Visualization": ["data visualization", "data visualisation"],
    "Power BI": ["power bi"],
    "Excel": ["excel", "ms excel"],
    "Linux": ["linux"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "AWS": ["aws", "amazon web services"],
    "CI/CD": ["ci/cd", "continuous integration", "continuous deployment"],
    "Networking": ["networking", "computer networks"],
    "Testing": ["testing", "unit testing", "pytest"],
    "Debugging": ["debugging", "debug"],
}

def extract_skills(text):
    normalized = text.lower()
    found = []
    for canonical, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            pattern = r"(?<![a-z0-9])" + re.escape(alias.lower()) + r"(?![a-z0-9])"
            if re.search(pattern, normalized):
                found.append(canonical)
                break
    return sorted(set(found))

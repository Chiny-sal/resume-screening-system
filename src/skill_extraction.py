import spacy
from spacy.matcher import PhraseMatcher

nlp = spacy.load("en_core_web_sm")

SKILLS_DB = [
    "python", "java", "c++", "sql", "excel", "power bi", "tableau",
    "machine learning", "deep learning", "nlp", "data visualization",
    "statistics", "communication", "leadership", "project management",
    "javascript", "react", "node.js", "aws", "docker", "kubernetes",
    "git", "github", "pandas", "numpy", "scikit-learn", "tensorflow",
    "pytorch", "spark", "hadoop", "html", "css", "django", "flask"
]

def build_matcher(skills_list):
    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
    patterns = [nlp.make_doc(skill) for skill in skills_list]
    matcher.add("SKILLS", patterns)
    return matcher

def extract_skills(text, matcher):
    doc = nlp(text)
    matches = matcher(doc)
    found_skills = set()
    for match_id, start, end in matches:
        span = doc[start:end]
        found_skills.add(span.text.lower())
    return found_skills
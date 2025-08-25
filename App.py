import re

def clean_text(text):
    """Simple text cleaner"""
    return text.lower().replace("\n", " ")

def extract_keywords(text):
    """Extract keywords (naive approach using unique words)"""
    words = re.findall(r"\b[a-z]{3,}\b", text.lower())
    return set(words)

def match_resume_to_job(resume_text, job_desc_text):
    resume_keywords = extract_keywords(resume_text)
    job_keywords = extract_keywords(job_desc_text)

    common = resume_keywords.intersection(job_keywords)
    score = (len(common) / len(job_keywords)) * 100 if job_keywords else 0

    return round(score, 2), common

if __name__ == "__main__":
    resume = """Experienced Python developer skilled in machine learning, data analysis, and web development."""
    job_desc = """Looking for a software engineer with Python, machine learning, and web development experience."""

    score, common = match_resume_to_job(resume, job_desc)
    print(f"Match Score: {score}%")
    print(f"Common Keywords: {', '.join(common)}")

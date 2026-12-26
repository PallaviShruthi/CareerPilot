import re
import pymupdf

SKILLS = {
    "Python": ["python"], "C++": ["c++", "cpp"], "Java": ["java"],
    "JavaScript": ["javascript"], "HTML/CSS": ["html", "css"],
    "Flask": ["flask"], "REST APIs": ["rest api", "rest apis", "restful"],
    "SQL": ["sql", "mysql", "postgresql"], "DBMS": ["dbms", "database management"],
    "Data structures": ["data structures", "dsa"], "Algorithms": ["algorithms", "dsa"],
    "OOP": ["oop", "object oriented", "object-oriented"],
    "Operating systems": ["operating system", "operating systems"],
    "Computer networks": ["computer networks", "networking"],
    "Git": ["git", "github"], "Machine learning": ["machine learning", "deep learning"],
    "MATLAB": ["matlab"], "Embedded C": ["embedded c"], "Verilog": ["verilog", "vhdl"],
}

def extract_text(pdf_bytes):
    with pymupdf.open(stream=pdf_bytes, filetype="pdf") as doc:
        return " ".join(page.get_text() for page in doc)

def find_skills(text):
    text = " ".join(text.lower().split())
    return {
        skill for skill, words in SKILLS.items()
        if any(re.search(rf"(?<![\w+#]){re.escape(w)}(?![\w+#])", text) for w in words)
    }

def compare(resume_text, job_text):
    have, need = find_skills(resume_text), find_skills(job_text)
    matched = sorted(have & need)
    missing = sorted(need - have)
    score = round(100 * len(matched) / len(need)) if need else None
    return {"matched": matched, "missing": missing, "score": score}
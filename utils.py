# utils.py

import re

EXIT_KEYWORDS = ["exit", "quit", "bye", "stop", "end"]
def validate_candidate_id(cid):
    return bool(re.match(r"^[A-Za-z0-9]{5,20}$", cid))

def is_exit_command(text):
    return text.lower().strip() in EXIT_KEYWORDS


def validate_name(name):
    return bool(re.match(r"^[A-Za-z\s]{2,50}$", name))


def validate_email(email):
    return bool(re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email))


def validate_phone(phone):
    return bool(re.match(r"^\d{10,15}$", phone))


def validate_experience(exp):
    try:
        val = int(exp)
        return val >= 0
    except:
        return False


def validate_text_field(text):
    return not text.isdigit() and len(text.strip()) > 2


def validate_tech_stack(text):
    return len(text.strip()) > 3


def parse_questions(raw_text):
    questions = []
    for line in raw_text.split("\n"):
        line = line.strip()
        if line and line[0].isdigit():
            questions.append(line)
    return questions

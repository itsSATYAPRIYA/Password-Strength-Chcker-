import re

def get_suggestions(password):
    suggestions = []

    if len(password) < 8:
        suggestions.append("Increase length to at least 8 characters")
    if not re.search(r"[a-z]", password):
        suggestions.append("Add lowercase letters")
    if not re.search(r"[A-Z]", password):
        suggestions.append("Add uppercase letters")
    if not re.search(r"[0-9]", password):
        suggestions.append("Add Numbers")
    if not re.search(r"[!@#$%^&*()<>?\":{}|<>]", password):
        suggestions.append("Add Special Characters")

    return suggestions 
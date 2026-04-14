from entropy import calculate_entropy
from suggestions import get_suggestions
from patterns import COMMON_PATTERNS

def check_password_strength(password):
    score = 0

    # Length scoring
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1

    # Pattern penalty
    for pattern in COMMON_PATTERNS:
        if pattern.lower() in password.lower():
            score -= 1

    entropy = calculate_entropy(password)
    suggestions = get_suggestions(password)

    # Strength classification
    if score <= 1:
        strength = "Weak"
    elif score <= 3:
        strength = "Moderate"
    else:
        strength = "Strong"

    return {
        "length": len(password),
        "entropy": entropy,
        "strength": strength,
        "suggestions": suggestions
    }
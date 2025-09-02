import re

def check_password_strength(password):
    score = 0
    remarks = ""

    # ----------------------
    # Length Criteria
    # ----------------------
    length = len(password)
    if length < 8:
        return 1, "Very Weak", "Password too short! Use at least 8 characters."
    elif 8 <= length <= 11:
        score += 2
    elif 12 <= length <= 15:
        score += 4
    else:  # 16+
        score += 6

    # ----------------------
    # Character Variety
    # ----------------------
    if re.search(r"[a-z]", password):  # lowercase
        score += 2
    if re.search(r"[A-Z]", password):  # uppercase
        score += 2
    if re.search(r"\d", password):     # digit
        score += 2
    if re.search(r"[@$!%*?&#^()_+=\-\[\]{};:,.<>]", password):  # special char
        score += 2

    # ----------------------
    # Penalties
    # ----------------------
    # Sequential characters
    sequences = ["1234", "abcd", "qwerty", "password", "1111", "0000"]
    for seq in sequences:
        if seq in password.lower():
            score -= 2
            remarks += f"Avoid common sequence: '{seq}'. "

    # Repeated chars
    if re.search(r"(.)\1{2,}", password):
        score -= 2
        remarks += "Avoid repeated characters. "

    # ----------------------
    # Strength evaluation
    # ----------------------
    if score <= 4:
        strength = "Weak"
        remarks += "Too weak. Add length, numbers, symbols, and mixed case."
    elif 5 <= score <= 8:
        strength = "Moderate"
        remarks += "Not bad, but could be stronger. Use more variety."
    elif 9 <= score <= 12:
        strength = "Strong"
        remarks += "Good password! Hard to guess."
    else:
        strength = "Very Strong"
        remarks += "Excellent password. Very secure."

    return max(score, 0), strength, remarks.strip()


if __name__ == "__main__":
    pwd = input("Enter your password: ")
    score, level, feedback = check_password_strength(pwd)
    print(f"\nPassword Score: {score}/14")
    print(f"Password Strength: {level}")
    print(f"Feedback: {feedback}")

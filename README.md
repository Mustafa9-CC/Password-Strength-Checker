#Password Strength Checker
This is a Python script that evaluates the strength of a given password based on length, 
character variety, and common weaknesses like sequences or repeated characters. 
It returns a score, strength level, and feedback to help users create stronger passwords. 

#Features

✅ Checks password length (minimum 8 characters recommended)

✅ Evaluates character variety (lowercase, uppercase, numbers, symbols)

✅ Penalizes common sequences (e.g., 1234, abcd, password, etc.)

✅ Detects repeated characters (e.g., aaa, 111)

✅ Provides a score (0–14) and strength rating:

  Very Weak
  Weak
  Moderate
  Strong
  Very Strong 

  #How It Works

Password Length
< 8 chars → Very Weak
8–11 chars → +2 points
12–15 chars → +4 points
16+ chars → +6 points

Character Variety
Lowercase letters → +2
Uppercase letters → +2
Digits → +2
Special characters → +2

Penalties
Contains common sequences (e.g., "1234", "password") → −2
Repeated characters (e.g., "aaa", "111") → −2

Final Evaluation
≤ 4 → Weak
5–8 → Moderate
9–12 → Strong
13–14 → Very Strong

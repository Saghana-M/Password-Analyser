import math
import string

common_pass= ['123456', 'password', '123456789', '12345678', '12345', '111111', '1234567', 'sunshine', 'qwerty', 'iloveyou',
               'princess', 'admin', 'welcome', '666666', 'abc123', 'football', '123123', 'monkey', '654321', '!@#$%^&*',
                'charlie', 'aa123456', 'donald', 'password1', 'qwerty123', 'zxcvbnm', '1q2w3e4r', '123qwe', '1234', '1qaz2wsx',
                'qazwsx', 'qwertyuiop', 'asdfghjkl', 'zxcvbn', 'passw0rd', 'starwars','letmein', 'trustno1', 'dragon',
               'baseball', 'superman', 'hello', 'freedom', 'whatever', 'qazwsxedc', 'football1', 'password123']

def calc_entropy(password: str) -> float:
    """Calculate the entropy of a password."""
    pool_size = 0
    if any(c.islower() for c in password):
        pool_size += 26
    if any(c.isupper() for c in password):
        pool_size += 26
    if any(c.isdigit() for c in password):
        pool_size += 10
    if any(c in string.punctuation for c in password):
        pool_size += len(string.punctuation)
    if any(c.isspace() for c in password):
        pool_size += 1 
    if pool_size == 0:
        return 0.0
    
    entropy = len(password) * math.log2(pool_size)
    return round(entropy, 2)

def score_password(password: str) -> dict:
    score = 0
    length = len(password)
    entropy = calc_entropy(password)

    if length >= 8:
        score += 20
    if length >= 12:
        score += 20
    if any(c.islower() for c in password):
        score += 10
    if any(c.isupper() for c in password):
        score += 10
    if any(c.isdigit() for c in password):
        score += 10
    if any(c in string.punctuation for c in password):
        score += 10
    if entropy >= 50:
        score += 20
    if password.lower() in common_pass:
        score=max(score-30,0)

    if score > 100:
        score = 100
    if score < 0:
        score = 0

    if score < 40:
        verdict = "Weak"
    elif score < 60:
        verdict = "Moderate"
    else:
        verdict = "Strong"

    return {"password": password, "length": length, "entropy": entropy, "score": score, "verdict": verdict}

def main():
    password = input("Enter a password to evaluate: ")
    result = score_password(password)
    print("\n"*3)
    print("**** Password Analyser ****")
    print(f"Password: {result['password']}")
    print(f"Length: {result['length']}")
    print(f"Entropy: {result['entropy']}")
    print(f"Score: {result['score']}")
    print(f"Verdict: {result['verdict']}")
    print("\n"*3)

if __name__ == "__main__":
    main()

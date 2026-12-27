PASSING_SCORE = 40


def average_score(scores):
    return sum(scores) / len(scores)


# Runs ONLY if you run `python grades.py` directly, NOT when imported
if __name__ == "__main__":
    print("Self-test average:", average_score([60, 80]))
def evaluate(prompt, response_a, response_b):

    score_a = 0
    score_b = 0

    # Length check (clarity proxy)
    if len(response_a) > len(response_b):
        score_a += 1
    else:
        score_b += 1

    # Keyword relevance check
    if prompt.lower() in response_a.lower():
        score_a += 1
    if prompt.lower() in response_b.lower():
        score_b += 1

    # Basic structure check
    if "." in response_a:
        score_a += 1
    if "." in response_b:
        score_b += 1

    # Decide winner
    if score_a > score_b:
        winner = "A"
    elif score_b > score_a:
        winner = "B"
    else:
        winner = "Tie"

    return f"""
Score A: {score_a}/3
Score B: {score_b}/3

Winner: {winner}

(This is a simulated evaluation without API)
"""
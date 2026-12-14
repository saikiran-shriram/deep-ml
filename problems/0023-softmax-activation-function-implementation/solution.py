import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    maximum = max(scores)
    scores = [value - maximum for value in scores]
    scores = [math.exp(v) for v in scores]
    total_e = sum(scores)
    result = [e/total_e for e in scores ]
    return result
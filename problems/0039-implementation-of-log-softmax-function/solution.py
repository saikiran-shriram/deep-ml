import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here
    maximum = np.max(scores)
    shifted = scores - maximum
    log_sum = np.log(np.sum(np.exp(shifted)))
    return shifted - log_sum
import numpy as np

def calculate_perplexity(probabilities: list[float]) -> float:
    """
    Calculate the perplexity of a language model given token probabilities.
    
    Args:
        probabilities: List of probabilities P(token_i | context) for each token
                      in the sequence, where each probability is in (0, 1]
    
    Returns:
        Perplexity value as a float
    """
    total = 0
    for i in range(len(probabilities)) :
        total += np.log(probabilities[i])
        mean = -total/len(probabilities)
    return np.exp(mean)
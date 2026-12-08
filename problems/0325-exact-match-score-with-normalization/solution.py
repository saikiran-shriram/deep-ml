import string

def exact_match_score(predictions: list[str], references: list[str]) -> float:
    """
    Calculate the exact match score between predictions and references.
    
    Args:
        predictions: List of predicted strings
        references: List of reference (ground truth) strings
    
    Returns:
        Exact match score as a float between 0 and 1
    """
    # Your code here
    if not predictions and not references:
        return 0.0
    def normalize(text):
        text = text.lower()
        text = text.translate(str.maketrans('', '', string.punctuation))
        text = " ".join(text.split())
        return text
    count = 0
    for i in range(len(predictions)) :
        if normalize(predictions[i]) == normalize(references[i]) :
            count += 1
    return count/len(predictions)
    
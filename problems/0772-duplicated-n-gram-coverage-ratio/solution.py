from collections import Counter
def dup_ngram_ratio(text: str, n: int) -> float:
    # Your code here
    n_grams = []
    tokens = text.split()
    if len(tokens) < n :
        return 0.0
    for i in range(len(tokens) - n + 1):
        gram = tuple(tokens[i:i+n])
        n_grams.append(gram)
    count = Counter(n_grams)
    duplicate_count = 0
    for gram, frequency in count.items():
        if frequency > 1:
            duplicate_count += frequency
    return round(duplicate_count/len(n_grams),4)
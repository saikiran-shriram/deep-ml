import numpy as np
from collections import Counter

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    data = np.array(data, dtype=float)
    mean = np.mean(data)
    median = np.median(data)
    counts = Counter(data)
    max_freq = max(counts.values())
    mode = int(min(key for key in counts if counts[key] == max_freq))
    variance = np.var(data)
    std = np.std(data)
    q1 = np.percentile(data, 25)
    q2 = np.percentile(data, 50)
    q3 = np.percentile(data, 75)
    iqr = q3 - q1
    return {'mean' : mean , 'median' : median , 'mode' : mode , 'variance' : variance , 'standard_deviation' : std , '25th_percentile' : q1 , '50th_percentile' : q2 , '75th_percentile' : q3 , 'interquartile_range': iqr}
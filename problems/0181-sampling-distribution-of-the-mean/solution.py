import numpy as np

def simulate_clt(num_samples: int, sample_size: int, distribution: str = 'uniform') -> float:
    """
    Compute the mean of sample means to demonstrate the sampling distribution.

    Args:
        num_samples: Number of independent samples to draw
        sample_size: Size of each sample
        distribution: 'uniform' (0,1) or 'exponential' (scale=1)

    Returns:
        Mean of the sample means (float)
    """
    # Your code here
    sample_means = []
    total = 0
    for i in range(num_samples) :
        if distribution == 'uniform':
            sample = np.random.uniform(0, 1, sample_size)
        else:
            sample = np.random.exponential(1, sample_size)
        total += np.mean(sample)
    return total/num_samples
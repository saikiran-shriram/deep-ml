import numpy as np
def dice_statistics(n: int) -> tuple[float, float]:
    """
    Compute the expected value and variance of a fair n-sided die roll.

    Args:
        n (int): Number of sides of the die

    Returns:
        tuple: (expected_value, variance)
    """
    # Your code here
    expected_value = np.sum(np.arange(1, n + 1))/n
    v = []
    total = 0
    for i in range(1,n+1) :
        v.append((i*i)- (expected_value*expected_value))
    variance = np.average(v)
    return (expected_value,variance)

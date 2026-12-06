import numpy as np

def zero_pad_image(img, pad_width):
    """
    Add zero padding around a grayscale image.
    
    Args:
        img: 2D list or numpy array of pixel values
        pad_width: integer number of pixels to pad on each side
    
    Returns:
        Padded image as 2D list with integer values,
        or -1 if input is invalid
    """
    # Write your code here
    arr = np.array(img)
    if arr.ndim != 2 :
        return -1
    if arr.shape[0] == 0 or arr.shape[1] == 0 :
        return -1
    if pad_width < 0 :
        return -1
    return np.pad(arr,pad_width).tolist()
    
    
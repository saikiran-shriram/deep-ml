import numpy as np

def rgb_to_grayscale(image):
    """
    Convert an RGB image to grayscale using luminosity method.
    
    Args:
        image: RGB image as list or numpy array of shape (H, W, 3)
               with values in range [0, 255]
    
    Returns:
        Grayscale image as 2D list with integer values,
        or -1 if input is invalid
    """
    result = []
    image = np.array(image)
    v = image.shape
    if image.ndim != 3 or v[0] ==0 or v[1] == 0:
        return -1
    if v[2] != 3 :
        return -1
    if np.any(image < 0) or np.any(image > 255):
        return -1
    for i in range(v[0]):    
        row = [] 
        for j in range(v[1]):
            pixel = image[i][j]
            grey = 0.299*(pixel[0]) + 0.587*(pixel[1]) + 0.114*(pixel[2])
            row.append(int(round(grey)))
        result.append(row)
    return result

"""Image scaling techniques for astronomical data"""
import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler

def min_max_scaling(image):
    """Min-Max normalization (0-1 range)"""
    return (image - image.min()) / (image.max() - image.min())

def z_score_scaling(image):
    """Z-score standardization"""
    return (image - image.mean()) / image.std()

def log_scaling(image, constant=1):
    """Logarithmic scaling for high dynamic range"""
    return np.log(image + constant)

def sqrt_scaling(image):
    """Square root scaling"""
    # Ensure non-negative values
    image_shifted = image - image.min()
    return np.sqrt(image_shifted)

def apply_all_scalings(image):
    """Apply all scaling methods and return results"""
    return {
        'original': image,
        'minmax': min_max_scaling(image),
        'zscore': z_score_scaling(image),
        'log': log_scaling(image),
        'sqrt': sqrt_scaling(image)
    }

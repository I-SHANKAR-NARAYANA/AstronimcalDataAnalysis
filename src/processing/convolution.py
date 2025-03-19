"""Convolution techniques for astronomical image processing"""
import numpy as np
import cv2
from scipy import ndimage

def gaussian_blur(image, sigma=1.0):
    """Apply Gaussian blur using different methods"""
    # Method 1: scipy ndimage
    scipy_result = ndimage.gaussian_filter(image, sigma=sigma)
    
    # Method 2: OpenCV (convert to uint8 first)
    img_norm = ((image - image.min()) / (image.max() - image.min()) * 255).astype(np.uint8)
    cv_result = cv2.GaussianBlur(img_norm, (0, 0), sigma)
    cv_result = cv_result.astype(float) / 255.0 * (image.max() - image.min()) + image.min()
    
    return scipy_result, cv_result

def custom_kernel_convolution(image, kernel):
    """Apply custom kernel convolution"""
    return ndimage.convolve(image, kernel)

def noise_reduction_kernels():
    """Common noise reduction kernels"""
    # Gaussian kernel
    gaussian_3x3 = np.array([[1, 2, 1], [2, 4, 2], [1, 2, 1]]) / 16
    
    # Average kernel
    average_3x3 = np.ones((3, 3)) / 9
    
    # Edge-preserving kernel
    edge_preserve = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
    
    return {
        'gaussian': gaussian_3x3,
        'average': average_3x3,
        'edge_preserve': edge_preserve
    }

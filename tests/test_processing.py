"""Tests for image processing functions"""
import numpy as np
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from processing.scaling import min_max_scaling, z_score_scaling
from processing.convolution import gaussian_blur

def test_min_max_scaling():
    """Test min-max scaling"""
    test_image = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    scaled = min_max_scaling(test_image)
    assert scaled.min() == 0.0
    assert scaled.max() == 1.0
    print("✓ Min-max scaling test passed")

def test_gaussian_blur():
    """Test Gaussian blur"""
    test_image = np.random.rand(50, 50)
    scipy_result, cv_result = gaussian_blur(test_image, sigma=1.0)
    assert scipy_result.shape == test_image.shape
    assert cv_result.shape == test_image.shape
    print("✓ Gaussian blur test passed")

if __name__ == "__main__":
    test_min_max_scaling()
    test_gaussian_blur()
    print("All tests passed!")

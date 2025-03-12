"""FITS file handling utilities"""
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

def load_fits_image(filepath):
    """Load FITS image and return data with WCS"""
    with fits.open(filepath) as hdul:
        data = hdul[0].data
        header = hdul[0].header
        wcs = WCS(header)
    return data, header, wcs

def save_fits_image(data, header, filepath):
    """Save numpy array as FITS image"""
    hdu = fits.PrimaryHDU(data, header=header)
    hdu.writeto(filepath, overwrite=True)

def get_image_stats(data):
    """Calculate basic statistics for image data"""
    return {
        'mean': np.mean(data),
        'std': np.std(data),
        'min': np.min(data),
        'max': np.max(data),
        'shape': data.shape
    }

"""Astronomical data querying using Astroquery"""
from astroquery.skyview import SkyView
from astroquery.simbad import Simbad
import numpy as np

def query_sky_image(target, survey='DSS', pixels=300):
    """Query astronomical survey images"""
    try:
        # Query SkyView for images
        img_list = SkyView.get_images(position=target, survey=survey, pixels=pixels)
        if img_list:
            return img_list[0][0].data, img_list[0][0].header
        return None, None
    except Exception as e:
        print(f"Query failed: {e}")
        return None, None

def create_sample_data():
    """Create sample astronomical data for testing"""
    # Simulate galaxy image with noise
    x, y = np.meshgrid(np.linspace(-5, 5, 100), np.linspace(-5, 5, 100))
    galaxy = 100 * np.exp(-(x**2 + y**2)/2) + np.random.normal(0, 5, (100, 100))
    
    # Simulate star field
    stars = np.random.poisson(2, (100, 100)).astype(float)
    bright_stars = np.zeros((100, 100))
    for i in range(5):  # Add 5 bright stars
        x_pos, y_pos = np.random.randint(10, 90, 2)
        bright_stars[y_pos-2:y_pos+3, x_pos-2:x_pos+3] = 50
    
    return {
        'galaxy': galaxy,
        'stars': stars + bright_stars,
        'combined': galaxy + stars + bright_stars
    }

def generate_sample_table_data():
    """Generate sample tabular astronomical data"""
    np.random.seed(42)
    n_objects = 200
    
    return {
        'ra': np.random.uniform(0, 360, n_objects),
        'dec': np.random.uniform(-90, 90, n_objects),
        'magnitude': np.random.normal(15, 2, n_objects),
        'redshift': np.random.exponential(0.5, n_objects),
        'type': np.random.choice(['galaxy', 'star', 'quasar'], n_objects)
    }

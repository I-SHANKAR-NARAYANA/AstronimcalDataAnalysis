"""Main analysis script demonstrating all capabilities"""
import numpy as np
import matplotlib.pyplot as plt
from utils.data_query import create_sample_data, generate_sample_table_data
from processing.convolution import gaussian_blur, noise_reduction_kernels, custom_kernel_convolution
from processing.scaling import apply_all_scalings
from visualization.plots import plot_image_comparison, plot_astronomical_data

def main():
    """Run complete astronomical data analysis pipeline"""
    print("Starting Astronomical Data Analysis Pipeline...")
    
    # 1. Generate sample data
    print("1. Generating sample astronomical data...")
    image_data = create_sample_data()
    table_data = generate_sample_table_data()
    
    # 2. Image processing demonstration
    print("2. Applying image processing techniques...")
    test_image = image_data['galaxy']
    
    # Apply convolution
    gaussian_smooth, cv_smooth = gaussian_blur(test_image, sigma=1.5)
    kernels = noise_reduction_kernels()
    edge_enhanced = custom_kernel_convolution(test_image, kernels['edge_preserve'])
    
    # Apply scaling techniques
    scaled_images = apply_all_scalings(test_image)
    
    # 3. Create visualizations
    print("3. Creating visualizations...")
    
    # Image processing comparison
    processing_comparison = {
        'Original': test_image,
        'Gaussian Blur': gaussian_smooth,
        'Edge Enhanced': edge_enhanced,
        'MinMax Scaled': scaled_images['minmax'],
        'Log Scaled': scaled_images['log'],
        'Z-Score': scaled_images['zscore']
    }
    
    fig1 = plot_image_comparison(processing_comparison)
    fig1.suptitle('Image Processing Techniques Comparison', fontsize=16)
    plt.savefig('../results/image_processing_comparison.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    # Astronomical data visualization
    fig2 = plot_astronomical_data(table_data)
    fig2.suptitle('Astronomical Survey Data Analysis', fontsize=16)
    plt.savefig('../results/astronomical_data_analysis.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    print("Analysis complete! Results saved to ../results/")

if __name__ == "__main__":
    main()

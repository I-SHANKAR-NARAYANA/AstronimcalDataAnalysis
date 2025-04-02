"""Astronomical data visualization functions"""
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

def plot_image_comparison(images_dict, titles=None, figsize=(15, 10)):
    """Plot multiple images for comparison"""
    n_images = len(images_dict)
    fig, axes = plt.subplots(2, 3, figsize=figsize)
    axes = axes.flatten()
    
    for i, (name, img) in enumerate(images_dict.items()):
        if i < len(axes):
            im = axes[i].imshow(img, cmap='gray', origin='lower')
            axes[i].set_title(name.title() if not titles else titles[i])
            axes[i].axis('off')
            plt.colorbar(im, ax=axes[i], fraction=0.046)
    
    # Hide unused subplots
    for j in range(i+1, len(axes)):
        axes[j].set_visible(False)
    
    plt.tight_layout()
    return fig

def plot_astronomical_data(data_dict):
    """Create comprehensive plots for astronomical tabular data"""
    df = pd.DataFrame(data_dict)
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    
    # Magnitude distribution
    axes[0,0].hist(df['magnitude'], bins=20, alpha=0.7, color='skyblue')
    axes[0,0].set_xlabel('Magnitude')
    axes[0,0].set_ylabel('Count')
    axes[0,0].set_title('Magnitude Distribution')
    
    # RA vs Dec scatter
    scatter = axes[0,1].scatter(df['ra'], df['dec'], c=df['magnitude'], 
                               cmap='viridis', alpha=0.6, s=20)
    axes[0,1].set_xlabel('Right Ascension (deg)')
    axes[0,1].set_ylabel('Declination (deg)')
    axes[0,1].set_title('Sky Position (colored by magnitude)')
    plt.colorbar(scatter, ax=axes[0,1])
    
    # Object type distribution
    type_counts = df['type'].value_counts()
    axes[0,2].bar(type_counts.index, type_counts.values, color=['coral', 'lightgreen', 'gold'])
    axes[0,2].set_xlabel('Object Type')
    axes[0,2].set_ylabel('Count')
    axes[0,2].set_title('Object Type Distribution')
    
    # Magnitude vs Redshift
    for obj_type in df['type'].unique():
        mask = df['type'] == obj_type
        axes[1,0].scatter(df[mask]['redshift'], df[mask]['magnitude'], 
                         label=obj_type, alpha=0.6)
    axes[1,0].set_xlabel('Redshift')
    axes[1,0].set_ylabel('Magnitude')
    axes[1,0].set_title('Magnitude vs Redshift')
    axes[1,0].legend()
    
    # Boxplot by type
    df.boxplot(column='magnitude', by='type', ax=axes[1,1])
    axes[1,1].set_xlabel('Object Type')
    axes[1,1].set_ylabel('Magnitude')
    axes[1,1].set_title('Magnitude Distribution by Type')
    
    # Pairplot-style correlation
    numeric_cols = ['ra', 'dec', 'magnitude', 'redshift']
    corr_data = df[numeric_cols].sample(50)  # Sample for clarity
    axes[1,2].scatter(corr_data['magnitude'], corr_data['redshift'], alpha=0.6)
    axes[1,2].set_xlabel('Magnitude')
    axes[1,2].set_ylabel('Redshift')
    axes[1,2].set_title('Sample Correlation Plot')
    
    plt.tight_layout()
    return fig

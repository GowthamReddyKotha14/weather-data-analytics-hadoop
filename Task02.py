#!/usr/bin/env python3
"""
Task 2: Temperature Statistics by Year
Calculates min/max/mean/median temperatures and creates visualizations
"""

import pandas as pd
import matplotlib.pyplot as plt

def main():
    # Read filtered data from Task 0
    input_file = 'task00_output.csv'
    output_file = 'task02_stats.csv'
    graph_file = 'graphs/task02_graphs.png'
    
    print(f"Reading data from {input_file}...")
    df = pd.read_csv(input_file)
    
    # Convert year to integer
    df['year_int'] = df['year'].astype(int)
    
    print(f"Calculating statistics for {len(df)} temperature records...")
    
    # Calculate yearly statistics
    yearly_stats = df.groupby('year_int')['temp'].agg([
        ('min_temp', 'min'),
        ('max_temp', 'max'),
        ('mean_temp', 'mean'),
        ('median_temp', 'median')
    ]).reset_index()
    
    yearly_stats.columns = ['year', 'min_temp', 'max_temp', 'mean_temp', 'median_temp']
    
    # Round to 2 decimal places
    yearly_stats = yearly_stats.round(2)
    
    print("\n" + "="*80)
    print("TASK 2 RESULTS: Temperature Statistics by Year")
    print("="*80)
    print(yearly_stats.to_string(index=False))
    
    # Create visualizations
    print(f"\nGenerating graphs...")
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('Temperature Analysis by Year', fontsize=16, fontweight='bold')
    
    # Graph 1: Minimum Temperature
    axes[0, 0].plot(yearly_stats['year'], yearly_stats['min_temp'], 
                    marker='o', color='blue', linewidth=2)
    axes[0, 0].set_title('Minimum Temperature by Year', fontsize=12, fontweight='bold')
    axes[0, 0].set_xlabel('Year')
    axes[0, 0].set_ylabel('Temperature (°C)')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Graph 2: Maximum Temperature
    axes[0, 1].plot(yearly_stats['year'], yearly_stats['max_temp'], 
                    marker='o', color='red', linewidth=2)
    axes[0, 1].set_title('Maximum Temperature by Year', fontsize=12, fontweight='bold')
    axes[0, 1].set_xlabel('Year')
    axes[0, 1].set_ylabel('Temperature (°C)')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Graph 3: Mean Temperature
    axes[1, 0].plot(yearly_stats['year'], yearly_stats['mean_temp'], 
                    marker='o', color='green', linewidth=2)
    axes[1, 0].set_title('Mean Temperature by Year', fontsize=12, fontweight='bold')
    axes[1, 0].set_xlabel('Year')
    axes[1, 0].set_ylabel('Temperature (°C)')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Graph 4: Median Temperature
    axes[1, 1].plot(yearly_stats['year'], yearly_stats['median_temp'], 
                    marker='o', color='orange', linewidth=2)
    axes[1, 1].set_title('Median Temperature by Year', fontsize=12, fontweight='bold')
    axes[1, 1].set_xlabel('Year')
    axes[1, 1].set_ylabel('Temperature (°C)')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(graph_file, dpi=300, bbox_inches='tight')
    print(f" Graphs saved to {graph_file}")
    
    # Save statistics
    yearly_stats.to_csv(output_file, index=False)
    print(f" Statistics saved to {output_file}")
    
    # Analysis
    print("\n" + "="*80)
    print("KEY OBSERVATIONS:")
    print("="*80)
    temp_range = yearly_stats['max_temp'].max() - yearly_stats['min_temp'].min()
    mean_1920 = yearly_stats[yearly_stats['year'] == 1920]['mean_temp'].values[0]
    mean_1940 = yearly_stats[yearly_stats['year'] == 1940]['mean_temp'].values[0]
    warming_trend = mean_1940 - mean_1920
    
    print(f"1. Temperature Range: {yearly_stats['min_temp'].min():.1f}°C to {yearly_stats['max_temp'].max():.1f}°C (span: {temp_range:.1f}°C)")
    print(f"2. Warming Trend: Mean temperature increased by {warming_trend:.2f}°C from 1920 to 1940")
    print(f"3. Coldest Year: {yearly_stats.loc[yearly_stats['mean_temp'].idxmin(), 'year']:.0f} ({yearly_stats['mean_temp'].min():.2f}°C)")
    print(f"4. Warmest Year: {yearly_stats.loc[yearly_stats['mean_temp'].idxmax(), 'year']:.0f} ({yearly_stats['mean_temp'].max():.2f}°C)")

if __name__ == '__main__':
    main()

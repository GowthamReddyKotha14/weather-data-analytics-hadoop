#!/usr/bin/env python3
"""
Task 3: Temperature Variability Analysis
Analyzes year-to-year temperature consistency and extreme variations
"""

import pandas as pd
import matplotlib.pyplot as plt

def main():
    # Read filtered data from Task 0
    input_file = 'task00_output.csv'
    output_file = 'task03_output.csv'
    graph_file = 'graphs/task03_variability.png'
    
    print(f"Reading data from {input_file}...")
    df = pd.read_csv(input_file)
    
    # Convert year to integer
    df['year_int'] = df['year'].astype(int)
    
    print(f"Analyzing temperature variability across {df['year_int'].nunique()} years...")
    
    # Calculate standard deviation (variability) per year
    variability = df.groupby('year_int')['temp'].std().reset_index()
    variability.columns = ['year', 'temp_std_dev']
    variability = variability.round(2)
    
    # Sort by variability (descending)
    variability_sorted = variability.sort_values('temp_std_dev', ascending=False)
    
    print("\n" + "="*70)
    print("TASK 3 RESULTS: Temperature Variability Analysis")
    print("="*70)
    print("\nYears with HIGHEST temperature variability (Top 10):")
    print(variability_sorted.head(10).to_string(index=False))
    
    print("\nYears with LOWEST temperature variability (Bottom 10):")
    print(variability_sorted.tail(10).to_string(index=False))
    
    # Create visualization
    print(f"\nGenerating variability graph...")
    plt.figure(figsize=(12, 6))
    plt.plot(variability['year'], variability['temp_std_dev'], 
             marker='o', color='purple', linewidth=2, markersize=6)
    plt.title('Temperature Variability by Year (Standard Deviation)', 
              fontsize=14, fontweight='bold')
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Standard Deviation (°C)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(graph_file, dpi=300, bbox_inches='tight')
    print(f" Graph saved to {graph_file}")
    
    # Save results
    variability_sorted.to_csv(output_file, index=False)
    print(f" Results saved to {output_file}")
    
    # Analysis
    print("\n" + "="*70)
    print("KEY INSIGHTS:")
    print("="*70)
    
    # Identify decades
    variability['decade'] = (variability['year'] // 10) * 10
    decade_avg = variability.groupby('decade')['temp_std_dev'].mean()
    
    print(f"\n1. Most Variable Year: {variability_sorted.iloc[0]['year']:.0f} (σ = {variability_sorted.iloc[0]['temp_std_dev']:.2f}°C)")
    print(f"2. Most Stable Year: {variability_sorted.iloc[-1]['year']:.0f} (σ = {variability_sorted.iloc[-1]['temp_std_dev']:.2f}°C)")
    print(f"\n3. Average Variability by Decade:")
    for decade, avg_std in decade_avg.items():
        print(f"   {int(decade)}s: {avg_std:.2f}°C")
    
    # Historical context
    most_variable_decade = decade_avg.idxmax()
    print(f"\n4. Historical Context:")
    print(f"   The {int(most_variable_decade)}s had the highest temperature variability.")
    if most_variable_decade == 1930:
        print(f"   This aligns with the Dust Bowl era (1930-1936), which caused")
        print(f"   extreme weather patterns and temperature fluctuations.")

if __name__ == '__main__':
    main()

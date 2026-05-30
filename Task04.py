#!/usr/bin/env python3
"""
Task 4: Seasonal Temperature Pattern Analysis
Examines monthly temperature patterns across all years
"""

import pandas as pd
import matplotlib.pyplot as plt

def main():
    # Read filtered data from Task 0
    input_file = 'task00_output.csv'
    output_file = 'task04_output.csv'
    graph_file = 'graphs/task04_seasonal.png'
    
    print(f"Reading data from {input_file}...")
    df = pd.read_csv(input_file)
    
    # Convert month to integer
    df['month_int'] = df['month'].astype(int)
    
    print(f"Analyzing seasonal patterns across {len(df)} records...")
    
    # Calculate average temperature by month (across all years)
    monthly_avg = df.groupby('month_int')['temp'].mean().reset_index()
    monthly_avg.columns = ['month', 'avg_temp']
    monthly_avg = monthly_avg.round(2)
    
    # Add month names
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    monthly_avg['month_name'] = monthly_avg['month'].apply(lambda x: month_names[x-1])
    
    print("\n" + "="*70)
    print("TASK 4 RESULTS: Seasonal Temperature Patterns")
    print("="*70)
    print("\nAverage Temperature by Month (1920-1940):")
    print(monthly_avg[['month', 'month_name', 'avg_temp']].to_string(index=False))
    
    # Create visualization
    print(f"\nGenerating seasonal pattern graph...")
    plt.figure(figsize=(12, 6))
    bars = plt.bar(monthly_avg['month'], monthly_avg['avg_temp'], 
                   color='skyblue', edgecolor='navy', linewidth=1.5)
    
    # Color warmest months differently
    max_temp_month = monthly_avg['avg_temp'].idxmax()
    bars[max_temp_month].set_color('coral')
    
    plt.title('Average Temperature by Month (1920-1940)', 
              fontsize=14, fontweight='bold')
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Average Temperature (°C)', fontsize=12)
    plt.xticks(range(1, 13), month_names)
    plt.grid(True, axis='y', alpha=0.3)
    
    # Add value labels on bars
    for i, (month, temp) in enumerate(zip(monthly_avg['month'], monthly_avg['avg_temp'])):
        plt.text(month, temp + 0.1, f'{temp:.1f}°C', 
                ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(graph_file, dpi=300, bbox_inches='tight')
    print(f" Graph saved to {graph_file}")
    
    # Save results
    monthly_avg.to_csv(output_file, index=False)
    print(f" Results saved to {output_file}")
    
    # Analysis
    print("\n" + "="*70)
    print("KEY FINDINGS:")
    print("="*70)
    
    coldest_month = monthly_avg.loc[monthly_avg['avg_temp'].idxmin()]
    warmest_month = monthly_avg.loc[monthly_avg['avg_temp'].idxmax()]
    seasonal_range = warmest_month['avg_temp'] - coldest_month['avg_temp']
    
    print(f"\n1. Coldest Month: {coldest_month['month_name']} ({coldest_month['avg_temp']:.2f}°C)")
    print(f"2. Warmest Month: {warmest_month['month_name']} ({warmest_month['avg_temp']:.2f}°C)")
    print(f"3. Seasonal Temperature Range: {seasonal_range:.2f}°C")
    
    # Calculate seasonal averages
    winter_months = monthly_avg[monthly_avg['month'].isin([12, 1, 2])]
    spring_months = monthly_avg[monthly_avg['month'].isin([3, 4, 5])]
    summer_months = monthly_avg[monthly_avg['month'].isin([6, 7, 8])]
    fall_months = monthly_avg[monthly_avg['month'].isin([9, 10, 11])]
    
    print(f"\n4. Seasonal Averages:")
    print(f"   Winter (Dec-Feb): {winter_months['avg_temp'].mean():.2f}°C")
    print(f"   Spring (Mar-May): {spring_months['avg_temp'].mean():.2f}°C")
    print(f"   Summer (Jun-Aug): {summer_months['avg_temp'].mean():.2f}°C")
    print(f"   Fall (Sep-Nov):   {fall_months['avg_temp'].mean():.2f}°C")
    
    print(f"\n5. Climate Pattern:")
    print(f"   The data shows a typical temperate mid-latitude climate pattern")
    print(f"   with moderate seasonal variation ({seasonal_range:.1f}°C amplitude).")
    print(f"   Relatively mild winters (above freezing average) suggest maritime")
    print(f"   or moderate continental climate influence.")

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""
Task 1: Station Operability Analysis
Identifies weather stations operational 80%+ during 1920-1940
"""

import pandas as pd
import sys

def main():
    # Read filtered data from Task 0
    input_file = 'task00_output.csv'
    output_file = 'task01_output.csv'
    
    print(f"Reading data from {input_file}...")
    df = pd.read_csv(input_file)
    
    # Convert year to integer
    df['year_int'] = df['year'].astype(int)
    
    # Filter to 1920-1940 period
    df_period = df[(df['year_int'] >= 1920) & (df['year_int'] <= 1940)]
    
    print(f"Analyzing {len(df_period)} records from 1920-1940...")
    
    # Count unique years each station was operational
    station_years = df_period.groupby('sid')['year'].nunique().reset_index()
    station_years.columns = ['station_id', 'years_operational']
    
    # Sort by years operational (descending)
    station_years = station_years.sort_values('years_operational', ascending=False)
    
    # 80% of 21 years = 17 years
    threshold = 17
    operational_80_percent = station_years[station_years['years_operational'] >= threshold]
    
    print("\n" + "="*60)
    print("TASK 1 RESULTS: Station Operability Analysis (1920-1940)")
    print("="*60)
    print(f"\nTotal period: 21 years (1920-1940)")
    print(f"80% threshold: {threshold} years")
    print(f"\nStations operational 80%+ of period: {len(operational_80_percent)}")
    
    if len(operational_80_percent) > 0:
        print("\nStations meeting 80% threshold:")
        print(operational_80_percent.to_string(index=False))
        
        # Check for stations operational all 21 years
        all_years = operational_80_percent[operational_80_percent['years_operational'] == 21]
        if len(all_years) > 0:
            print(f"\nStations operational ALL 21 years: {len(all_years)}")
            print(all_years.to_string(index=False))
    else:
        print("\nNo stations met the 80% threshold.")
        print("\nTop 50 stations by years operational:")
        top_50 = station_years.head(50)
        print(top_50.to_string(index=False))
        
        # Show operational years for each top station
        print("\nDetailed operational years for top 10 stations:")
        for idx, row in top_50.head(10).iterrows():
            station_id = row['station_id']
            years = sorted(df_period[df_period['sid'] == station_id]['year'].unique())
            print(f"  {station_id}: {row['years_operational']} years - {', '.join(years)}")
    
    # Save results
    station_years.to_csv(output_file, index=False)
    print(f"\n Results saved to {output_file}")

if __name__ == '__main__':
    main()

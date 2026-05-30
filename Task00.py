#!/usr/bin/env python3
"""
Task 0: Filter Weather Stations
Filter to keep only stations that were operational (2+ observations per month) in each year.
"""

from mrjob.job import MRJob
from mrjob.step import MRStep
from collections import defaultdict
import re


class FilterWeatherStations(MRJob):
    
    def steps(self):
        return [
            MRStep(mapper=self.mapper_extract_observations,
                   reducer=self.reducer_count_observations),
            MRStep(reducer=self.reducer_filter_operational)
        ]
    
    def mapper_extract_observations(self, _, line):
        """
        Parse each line and extract: station_id, year, month, temperature
        Emit: (station_id, year, month) -> temperature
        """
        # Skip header lines or invalid lines
        if not line or line.startswith('USAF') or len(line) < 93:
            return
        
        try:
            # Extract fields from fixed-width format
            station_id = line[0:6].strip()  # USAF station ID
            date_time = line[15:27].strip()  # YYMMDDHHMMSS format
            temp_str = line[87:93].strip()  # Temperature field
            
            # Skip if essential fields are missing
            if not station_id or not date_time or len(date_time) < 6:
                return
            
            # Parse date: YYMMDDHHMMSS
            year_2digit = date_time[0:2]
            month = date_time[2:4]
            
            # Convert 2-digit year to 4-digit (19xx for our dataset)
            year = "19" + year_2digit
            
            # Parse temperature (in tenths of degrees Celsius)
            # Missing values are represented as 9999 or ****
            if temp_str in ['9999', '****', ''] or '*' in temp_str:
                return  # Skip missing temperature readings
            
            try:
                temperature = int(temp_str) / 10.0  # Convert to actual degrees
            except ValueError:
                return  # Skip if temperature is not a valid number
            
            # Emit: (station_id, year, month) -> temperature
            key = (station_id, year, month)
            yield key, temperature
            
        except (IndexError, ValueError):
            # Skip malformed lines
            return
    
    def reducer_count_observations(self, key, temperatures):
        """
        Count observations per station-year-month
        Emit: (station_id, year) -> (month, count, avg_temp)
        """
        station_id, year, month = key
        
        # Count observations and calculate average temperature
        temp_list = list(temperatures)
        count = len(temp_list)
        avg_temp = sum(temp_list) / count if count > 0 else 0
        
        # Emit: (station_id, year) -> (month, count, avg_temp)
        yield (station_id, year), (month, count, avg_temp)
    
    def reducer_filter_operational(self, key, month_data):
        """
        Filter stations: keep only years where station had ≥2 observations 
        for EVERY month (all 12 months)
        Emit: station_id -> (year, month, avg_temp)
        """
        station_id, year = key
        
        # Collect all month data
        month_counts = {}
        month_temps = {}
        
        for month, count, avg_temp in month_data:
            month_counts[month] = count
            month_temps[month] = avg_temp
        
        # Check if station was operational:
        # Must have ≥2 observations for ALL 12 months
        months_required = [f"{i:02d}" for i in range(1, 13)]  # ['01', '02', ..., '12']
        
        is_operational = True
        for month in months_required:
            if month not in month_counts or month_counts[month] < 2:
                is_operational = False
                break
        
        # If operational, emit data for all months
        if is_operational:
            for month in months_required:
                if month in month_temps:
                    # Output format: station_id -> year, month, temperature
                    yield station_id, (year, month, month_temps[month])


if __name__ == '__main__':
    FilterWeatherStations.run()

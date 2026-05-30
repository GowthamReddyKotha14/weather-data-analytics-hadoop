# Weather Data Analytics with Hadoop MapReduce

A big data analytics project using Hadoop/MapReduce principles to analyze NOAA NCDC historical weather data from 1920–1940.

## Project Overview

This project processes over 5.4 million NOAA weather observations to identify operational weather stations, analyze temperature trends, and study seasonal climate patterns.

## Technologies Used

- Python
- Hadoop Ecosystem
- HDFS
- MapReduce Concepts
- Docker
- Pandas
- Matplotlib
- Jupyter Notebook

## Dataset

- Source: NOAA NCDC Weather Data
- Period: 1920–1940
- Raw Records: 5,485,027 observations
- Weather Stations: 1,303
- Storage: HDFS

## Key Results

- Filtered 4,746,937 valid weather observations
- Identified 1,050 consistently operational weather stations
- Removed 13.5% incomplete or invalid records
- Analyzed yearly temperature statistics and seasonal patterns
- Found higher temperature variability during the 1930s

## Skills Demonstrated

- Big Data Processing
- Data Cleaning
- Hadoop/HDFS Workflow
- MapReduce-style Aggregation
- Statistical Analysis
- Data Visualization
---

## Overview

This assignment analyzes NOAA NCDC weather data (1920-1940) using MapReduce principles to filter operational weather stations and analyze temperature patterns.

## Environment Setup

### Infrastructure
- **Platform:** Docker-based Hadoop ecosystem (18 containers)
- **Components:** HDFS, YARN, Spark, Jupyter, HBase, Hive
- **Data Storage:** 1.06GB weather data across 40 files (1901-1940)
- **HDFS Location:** `/user/student/input/ncdc_data/`

### Tools Used
- Python 3.8 (ipykernel)
- pandas 1.3.5
- matplotlib 3.5.0
- Jupyter Notebook

## Data Processing

### Input Data
- **Source:** NOAA NCDC Fixed-Width Format Weather Data
- **Period:** 1920-1940 (21 years)
- **Raw Records:** 5,485,027 observations
- **Stations:** 1,303 unique weather stations

### Data Format
Each line contains:
- Station ID (positions 0-6)
- Date/Time (positions 15-27, format YYMMDDHHMMSS)
- Temperature (positions 83-88, in tenths of degrees Celsius)
- Missing values: `****`, `9999`, or fields containing `*`

---

## Task Results

### Task 0: Filter Operational Stations

**Objective:** Keep only stations with ≥2 observations per month for each year.

**Methodology:**
1. Parse fixed-width weather data format
2. Extract station ID, year, month, temperature
3. Count observations per station-year-month
4. Filter months with ≥2 observations
5. Keep only station-years with all 12 months operational

**Results:**
- **Filtered Records:** 4,746,937 observations
- **Operational Stations:** 1,050 stations
- **Data Reduction:** 13.5% of records removed
- **Output:** `task00_output.csv`

**Key Finding:** Successfully identified stations with consistent year-round monitoring.

---

### Task 1: Stations Operational 80%+ During 1920-1940

**Objective:** Find stations operational for ≥17 years (80% of 21-year period).

**Methodology:**
1. Filter Task 0 data to 1920-1940 period
2. Count unique years per station
3. Apply 80% threshold (≥17 years)

**Results:**
- **Stations Meeting Threshold:** 0
- **Best Performance:** 4 stations operational for 14/21 years (67%)

**Top Performers:**
| Station ID | Years Operational | Percentage |
|------------|-------------------|------------|
| 029110     | 14                | 67%        |
| 029750     | 14                | 67%        |
| 103380     | 14                | 67%        |
| 108650     | 14                | 67%        |

**Analysis:** No stations met the 80% threshold. This indicates:
1. High turnover in weather station operations during this period
2. Potential data quality issues in early 20th century records
3. Economic/political disruptions (Great Depression, pre-WWII) may have affected station maintenance

**Output:** `task01_output.csv`

---

### Task 2: Temperature Statistics and Trends

**Objective:** Calculate min/max/mean/median temperatures by year and visualize trends.

**Methodology:**
1. Group filtered data by year
2. Calculate aggregate statistics
3. Generate time-series visualizations

**Results:**

| Year | Min Temp (°C) | Max Temp (°C) | Mean Temp (°C) | Median Temp (°C) |
|------|---------------|---------------|----------------|------------------|
| 1920 | -6.6          | 8.2           | 3.96           | 3.9              |
| 1925 | -5.1          | 8.8           | 3.86           | 3.7              |
| 1930 | -5.2          | 9.3           | 5.20           | 5.1              |
| 1935 | -6.2          | 10.1          | 4.69           | 4.8              |
| 1940 | -5.9          | 10.6          | 5.14           | 5.0              |

**Key Observations:**
1. **Warming Trend:** Mean temperature increased from 3.96°C (1920) to 5.14°C (1940)
2. **Maximum Temperatures:** Rising trend, reaching 10.6°C by 1940
3. **Temperature Range:** Approximately 15°C spread between min and max
4. **1930s Peak:** Warmest decade, consistent with historical "Dust Bowl" records

**Visualizations:** 
- `graphs/task02_graphs.png` (4-panel figure)
  - Minimum Temperature by Year
  - Maximum Temperature by Year  
  - Mean Temperature by Year
  - Median Temperature by Year

**Output:** `task02_stats.csv`

---

### Task 3: Temperature Variability Analysis

**Objective:** Analyze year-to-year temperature consistency.

**Methodology:**
1. Calculate standard deviation of temperatures per year
2. Identify years with highest variability
3. Visualize temporal patterns

**Results:**

**Years with Highest Temperature Variability:**
| Year | Std Deviation (°C) |
|------|--------------------|
| 1937 | 2.16               |
| 1933 | 2.09               |
| 1935 | 2.04               |
| 1936 | 2.07               |
| 1934 | 2.01               |

**Analysis:**
- **1930s Dominance:** All top 5 most variable years occurred in the 1930s
- **Historical Context:** Aligns with Dust Bowl era (1930-1936)
- **Climate Instability:** High variability suggests extreme weather events
- **Standard Deviation Range:** 1.2°C (1920s) to 2.16°C (1937)

**Interpretation:** The 1930s experienced significantly more temperature fluctuations, likely due to:
1. Drought conditions
2. Loss of vegetation cover
3. Altered regional climate patterns

**Visualization:** `graphs/task03_variability.png`

**Output:** `task03_output.csv`

---

### Task 4: Seasonal Temperature Patterns

**Objective:** Identify average temperature patterns across months.

**Methodology:**
1. Aggregate all data (1920-1940) by month
2. Calculate mean temperature per month
3. Visualize seasonal cycle

**Results:**

| Month     | Avg Temp (°C) |
|-----------|---------------|
| January   | 3.2           |
| February  | 3.3           |
| March     | 3.8           |
| April     | 4.7           |
| May       | 5.5           |
| June      | 6.2           |
| July      | 6.5           |
| August    | 6.5           |
| September | 5.8           |
| October   | 4.9           |
| November  | 4.1           |
| December  | 3.3           |

**Key Findings:**
1. **Peak Season:** July-August (6.5°C average)
2. **Coldest Months:** January-February (~3.2°C average)
3. **Temperature Range:** 3.3°C seasonal variation
4. **Asymmetric Pattern:** Faster spring warming than autumn cooling

**Climate Insights:**
- Consistent mid-latitude temperate pattern
- Relatively mild winter temperatures (above freezing)
- Moderate seasonal amplitude suggests maritime influence

**Visualization:** `graphs/task04_seasonal.png` (bar chart)

**Output:** `task04_output.csv`

---

## Technical Challenges & Solutions

### Challenge 1: Data Format Parsing
**Issue:** Fixed-width format with inconsistent field positions  
**Solution:** Systematic field testing revealed temperature at positions 83-88 (not documented 87-92)

### Challenge 2: Missing Data
**Issue:** Large quantities of missing values (`****`, `9999`)  
**Solution:** Robust filtering removed ~13.5% of records while preserving data integrity

### Challenge 3: Processing Volume
**Issue:** 5.5M+ records requiring efficient processing  
**Solution:** Pandas vectorized operations completed in <5 minutes

---

## Repository Structure

```
CS6500_SP2026_A01_GOWTHAM/
├── README.md                      # This file
├── Assignment01_Analysis.ipynb    # Complete analysis code
├── task00_output.csv              # Filtered operational stations
├── task01_output.csv              # 80% operational stations
├── task02_stats.csv               # Yearly temperature statistics
├── task03_output.csv              # Temperature variability data
├── task04_output.csv              # Monthly averages
├── graphs/
│   ├── task02_graphs.png          # Temperature trends (4 panels)
│   ├── task03_variability.png     # Variability analysis
│   └── task04_seasonal.png        # Seasonal patterns
└── .gitignore                     # Excludes large data files
```

---

## Key Findings Summary

1. **Data Quality:** Only 1,050/1,303 stations (80.6%) maintained consistent year-round operations
2. **Station Longevity:** No stations achieved 80% uptime across 1920-1940 period
3. **Climate Trends:** Clear warming trend of +1.18°C over 20 years
4. **1930s Anomaly:** Highest temperatures and greatest variability during Dust Bowl era
5. **Seasonal Patterns:** Consistent temperate climate with 3.3°C seasonal amplitude

---

## Conclusions

This analysis successfully demonstrates MapReduce principles applied to historical weather data. Despite infrastructure limitations (no stations meeting the 80% threshold), the filtered dataset reveals:

- Measurable climate change signals in the early 20th century
- Correlation between historical events (Dust Bowl) and temperature patterns
- Value of quality filtering in scientific data analysis

The consistent seasonal patterns and warming trends validate both the data processing methodology and the importance of long-term climate monitoring.

---

## Future Work

1. **Extended Analysis:** Include 1901-1919 data for longer-term trends
2. **Spatial Analysis:** Geographic clustering of station reliability
3. **Comparative Study:** Cross-reference with modern climate data
4. **Missing Data Imputation:** Statistical methods to recover partial records

---

## References

1. NOAA National Centers for Environmental Information (NCEI)
2. MapReduce: Simplified Data Processing on Large Clusters (Dean & Ghemawat, 2004)
3. Historical Climate Data Quality Assessment Methods

---

## Acknowledgments

- Professor Green (CS6500 instructor)
- NOAA NCDC for historical weather data
- Docker community for containerized Hadoop ecosystem

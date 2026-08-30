# Food Delivery Data Analysis

## Overview
This project analyzes a food-delivery dataset (38,964 records, 22 columns) using Python and Pandas to extract meaningful insights that can help a food-delivery company improve delivery performance. No Machine Learning is used — all findings come from data analysis, statistics, and Pandas groupby operations.

## How to Run
1. Open the project folder in a local Python environment
2. Install requirements from `requirements.txt`
3. Run the dashboard with: `streamlit run app.py`
4. Open the local URL shown in the terminal

## Dataset
- 38,964 delivery records
- 22 columns including delivery-person info, location, timing, weather, traffic, vehicle condition, city, distance, and delivery time

## Data Cleaning Decisions
- **Delivery_person_Age** (1,019 missing values) → filled with median age (robust to outliers)
- **Delivery_person_Ratings** (1,055 missing values) → filled with median rating (robust to outliers)
- **Time_Orderd** (835 missing values) → rows dropped, since order time cannot be reliably estimated
- No duplicate records were found in the dataset
- Column `Time_taken (min)` renamed to `Time_taken_min` for easier coding
- No out-of-range/invalid values were found (all ages, ratings, etc. were within valid bounds)

## Basic Statistics
| Metric | Value |
|---|---|
| Total Deliveries | 38,129 |
| Average Delivery Time | 26.58 min |
| Minimum Delivery Time | 10 min |
| Maximum Delivery Time | 54 min |
| Average Distance | 9.76 km |
| Average Speed | 23.58 km/h |
| Average Delivery Person Rating | 4.63 |
| Average Delivery Person Age | 29.6 years |

## Answers to the 3 Competition Questions

**Q1 — Traffic Impact:** "Jam" traffic has the highest average delivery time at **31.42 minutes**, compared to "Low" traffic at 21.50 minutes.

**Q2 — Distance Impact:** The correlation between distance and delivery time is **0.32** (moderate positive correlation) — as distance increases, delivery time tends to increase, though other factors (traffic, weather) have a stronger influence.

**Q3 — Combined Conditions:** The combination of **Fog weather + Jam traffic** has the highest average delivery time at **36.88 minutes**.

## Visualizations
- `outputs/chart1_traffic.png` — Bar chart: Average Delivery Time by Traffic Density
- `outputs/chart2_distance.png` — Scatter plot: Delivery Distance vs Delivery Time

## Business Insights

**1. Traffic jam is the single biggest delay factor.**
Deliveries during "Jam" traffic take 31.42 minutes on average vs 21.50 minutes during "Low" traffic — a 46% increase. The company should build traffic-aware ETA predictions and consider alternate routing for jam-heavy zones.

**2. Weather and traffic compound each other — Fog + Jam is the worst case.**
This combination averages 36.88 minutes, nearly 10 minutes above the overall average. On high-risk weather+traffic days, the company should increase delivery time buffers shown to customers.

**3. Batching too many orders per trip significantly increases delivery time.**
Average time rises from 23.15 min (0 batched deliveries) to 47.88 min (3 batched deliveries) — more than double. A batching cap (max 1–2 orders per trip) would protect individual customer wait times.

**4. Distance alone is not the dominant factor in delivery time.**
With only a 0.32 correlation, ETA models should weigh traffic and batching more heavily than raw distance.

**5. Older/more experienced riders are slower, not faster.**
Riders aged 30–40 average ~29.7 minutes per delivery vs 23.3 minutes for the youngest group (19–25) — worth investigating for route-assignment optimization.

## Project Structure
```
food-delivery-analysis/
├── app.py                         # Streamlit dashboard
├── food_delivery_dataset.csv     # Source dataset
├── outputs/                      # Generated analysis outputs
├── requirements.txt
├── readme.md
└── notebook files / analysis scripts
```

## Requirements
See `requirements.txt`. Main libraries: pandas, matplotlib, seaborn, streamlit

## Important Notes
- The 3 competition questions are answered **programmatically** (via Pandas groupby/corr), not hardcoded
- The dashboard runs locally without any API key or AI service
- No Machine Learning was used, per project requirements
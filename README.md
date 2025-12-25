# Project #1 — Sales Forecasting (Exploratory Analysis)

## Overview
This project focuses on working with a historical sales dataset to understand, clean, transform, and analyze the data using **Python and Pandas**.  
The goal is to build a simple and clear data analysis pipeline, following best practices for data manipulation and exploratory data analysis.

The dataset may contain **missing values, duplicates, and inconsistencies**, which are handled during the data cleaning phase.

---

## Dataset Structure
The dataset follows this structure:

- **Date** — date of the sale  
- **Product** — product name or product code  
- **Sales** — quantity sold on that day  
- **Price** — unit price (optional)

---

## Project Structure and Tasks

### Part 1 — Data Loading and Exploration
- Load the dataset using Pandas
- Display the first rows of the dataset
- Inspect the dataset structure using `.info()`
- Generate descriptive statistics using `.describe()`

---

### Part 2 — Data Cleaning
- Handle missing values (e.g. replacing with `0` or the column mean)
- Remove duplicate rows
- Ensure correct data types:
  - Dates converted to `datetime`
  - Sales and prices converted to numeric values

---

### Part 3 — Exploratory Data Analysis
- Calculate total sales per product
- Identify the best-selling and least-selling products (including ties)
- Compute average daily sales

---

## Technologies Used
- Python
- Pandas
- NumPy

---

## Notes
If no external dataset is provided, the script generates a sample dataset that simulates common real-world data issues (missing values, duplicates, inconsistent formats) to demonstrate the full analysis workflow.

---

## How to Run
```bash
python previsioni_vendite.py

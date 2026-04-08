GA4 Data Extraction Pipeline (POC)
Overview

This project demonstrates an end-to-end data pipeline using Google Analytics 4 (GA4) APIs.

Problem

Initially, the GA4 Data API returned no data because the property had no tracked events.

Solution

To resolve this, I implemented both data ingestion and data extraction:

1. Data Ingestion
Used GA4 Measurement Protocol API
Simulated user events using Python
Sent events like purchase and page_view into GA4
2. Data Extraction
Used GA4 Data API (run_report)
Extracted metrics:
Active Users
Sessions
Extracted dimensions:
Date
Country
Device Category
Architecture

# GA4 Data Extraction Pipeline (POC)

## Overview

This project demonstrates an end-to-end data pipeline using Google Analytics 4 (GA4) APIs.

## Problem

Initially, the GA4 Data API returned no data because the property had no tracked events.

## Solution

To resolve this, I implemented both data ingestion and data extraction:

### 1. Data Ingestion

* Used GA4 Measurement Protocol API
* Simulated user events using Python
* Sent events like purchase and page_view into GA4

### 2. Data Extraction

* Used GA4 Data API (`run_report`)
* Extracted metrics:

  * Active Users
  * Sessions
* Extracted dimensions:

  * Date
  * Country
  * Device Category

## Architecture

send_data.py → GA4 → poc_ga4.py → CSV output

## Files

* `send_data.py` → Sends event data into GA4
* `poc_ga4.py` → Fetches analytics data using GA4 API
* `test.html` → Optional local tracking setup
* `requirements.txt` → Python dependencies

## How to Run

### 1. Install dependencies

pip install -r requirements.txt

### 2. Send data to GA4

python send_data.py

### 3. Fetch data

python poc_ga4.py

## Output

* Generates a CSV file with:

  * date
  * country
  * device
  * sessions
  * active users

## Key Learnings

* GA4 API only returns processed (not realtime) data
* Data ingestion is required before extraction
* Measurement Protocol enables programmatic testing

## Tech Stack

* Python
* Google Analytics 4 Data API
* Measurement Protocol API
* Pandas


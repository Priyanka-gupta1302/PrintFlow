## README 

## Problem Statement – PrintFlow

A small photocopy and printing shop near my home handles different types of student printing requirements, including black-and-white printing, colour printing and binding.

During busy periods, estimating the completion time of each order can become difficult because different jobs require different amounts of processing time. This can lead to inaccurate waiting-time estimates and difficulty managing customer expectations.

The shop needs a simple tool that analyses its previous completed printing jobs and estimates the time required for a new order using actual historical job data.

## Proposed solution:
PrintFlow, a lightweight Python-based print-job duration estimator that uses locally collected printing records to calculate an approximate completion time.

## Real problem and person
- Place and date observed: 29/12/26, Near my home
- Person helped (name/role, with permission): Pankaj Gupta, Owner of the shop
- Problem confirmed by conversation: After discussing the daily order-management process with Pankaj Gupta, I understood that estimating printing completion time is a practical challenge at the shop. Different orders require different amounts of time depending on the number of pages, copies, colour printing and binding requirements. During busy periods, managing multiple pending orders and informing customers about their expected waiting time becomes more difficult.

The conversation confirmed that a simple tool that uses actual printing-job records to estimate completion time could help the shopkeeper manage orders more efficiently and provide customers with a more realistic waiting-time estimate.

## What it does
Reads `data.csv`, validates basic fields, calculates median historical minutes per page-copy unit, and estimates the duration of a new job. It also estimates the workload represented by currently pending jobs.

## Setup
```bash
python -m venv .venv
# Windows:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Data
The submitted `data.csv` must contain at least 20 genuine entries collected by me. No generated, downloaded or API data is used.

Columns: `job_id,date,pages,copies,colour,binding,actual_minutes,status`

Accepted values:
- `colour`: `bw` or `colour`
- `binding`: `none`, `staple` or `spiral`
- `status`: `completed` or `pending`
- Completed jobs need a positive `actual_minutes`.
- Pending jobs may leave `actual_minutes` blank.

## What it gets wrong
- Historical timings may not represent a machine fault or unusual interruption.
- The small dataset may not contain enough examples of every job type.
- It does not model staff availability, urgent jobs or finishing steps not captured in the CSV.
- It gives an estimate, not a guaranteed delivery time.

## Evidence
- RESEARCH.md
- FIELDWORK.md
- REFLECTION.md (written by me without AI)
- Two permitted timestamped photos (attached in the FIELDWORK.md)
- Three-minute screen recording: ["C:\Users\Priyanka Gupta\Downloads\README.md - FIRE AI - Visual Studio Code 2026-12-31 18-03-30_merged.mp4"]

## AI use
AI-assisted chats used during development are exported in `ai-chats/`. Fieldwork and personal reflection are my own.

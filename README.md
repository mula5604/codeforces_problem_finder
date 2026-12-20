# Codeforces Problem Finder

Picks a random Codeforces problem by rating and tags, and skips problems you've already solved.

## Setup

1. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```
2. Install the requirements:
   ```
   pip install -r requirements.txt
   ```
3. Inside of main.py replace handle with your handle
   ```
   handle = "YOUR_HANDLE" 
   ```

## Usage

Run:
```
python src/main.py
```
Enter a rating and, optionally, comma-separated tags (for example `dp, math`).
Problems matching the most tags are preferred.

## How it works

Uses the public Codeforces API (`problemset.problems` and `user.status`). No API key is needed.

## Ideas for later

- Filter by newer contests using `contestId`

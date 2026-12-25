# Codeforces Problem Finder

Picks a random Codeforces problem by rating and tags, and skips problems you've already solved.

## Setup

```
pip install codeforces-problem-finder
```

## Usage

```
problem-finder
```

It asks for:

- your Codeforces handle (only if you haven't saved it)
- a problem rating (for example `1200`)
- tags, separated by commas (for example `dp, math`), or leave empty
- whether to only show problems from 2024 onwards (Because that is around the time they have gotten harder for their rating)

Problems matching the most tags are preferred.

### Save your handle (optional)

```
problem-finder-setup
```

This saves your handle so you don't have to type it every time. Run it again to change it.

The handle is stored in your home folder, in `.codeforces_problem_finder_config.txt`.

## How it works

Uses the public Codeforces API (`problemset.problems` and `user.status`). No API key is needed.

## Development

From a clone of this repo, on Windows:

```
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
python -m pytest
```
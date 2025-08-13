# TMDB CLI Tool

A simple Command Line Interface (CLI) application to fetch and display movie information from **The Movie Database (TMDB)** API.  
This project is built with Python and uses the `requests` library to make API calls.

https://roadmap.sh/projects/tmdb-cli

---

## Features
- Fetch and display:
  - Now Playing movies (`playing`)
  - Popular movies (`popular`)
  - Top Rated movies (`top`)
  - Upcoming movies (`upcoming`)
- Show the top 10 results with release date and average rating.
- Handle API errors and invalid inputs gracefully.

---

API_KEY=your_tmdb_api_key_here

## Installation & Setup

```bash
pip install -r requirements.txt
python main.py --type playing
python main.py --type popular
python main.py --type top
python main.py --type upcoming

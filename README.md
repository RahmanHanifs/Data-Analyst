# Fake Jobs Web Scraper

Simple Python script to scrape job listings from [Real Python Fake Jobs](https://realpython.github.io/fake-jobs/) and save them to a CSV file.
https://roadmap.sh/projects/job-listings-scraper

## Extracted Fields

- `Job_Title` — Job posting title (`h2.title.is-5`)
- `Company` — Company name (`h3.subtitle.is-6.company`)
- `Location` — Job location (`p.location`)
- `URL` — Job detail / apply page URL (`a.card-footer-item`)

## Requirements

- Python 3.x
- `requests`
- `beautifulsoup4`

Install dependencies:

```bash
pip install requests beautifulsoup4
```

## Usage

Run the script 

```bash
python webscrapping.py
```


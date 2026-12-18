import csv
from pathlib import Path
import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"
OUTPUT_CSV = Path(__file__).with_name("fake_jobs.csv")
FIELDNAMES = ["job_title", "company_name", "location", "job_url"]


def get_text(element) -> str:
    return element.get_text(strip=True) if element else ""


def extract_job_url(card) -> str:
    links = card.find_all("a", href=True)
    for link in links:
        if link.get_text(strip=True).lower() == "apply":
            return link["href"].strip()
    return links[0]["href"].strip() if links else ""


def scrape_jobs(url: str = URL) -> list[dict[str, str]]:
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    cards = soup.select("div.card-content")

    jobs = []
    for card in cards:
        title = get_text(card.find("h2"))
        company = get_text(card.find("h3"))
        location = get_text(card.find("p", class_="location") or card.find("p"))
        job_url = extract_job_url(card)

        if not any([title, company, location, job_url]):
            continue

        jobs.append(
            {
                "job_title": title,
                "company_name": company,
                "location": location,
                "job_url": job_url,
            }
        )
    return jobs


def save_to_csv(jobs: list[dict[str, str]], output_path: Path = OUTPUT_CSV) -> None:
    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(jobs)


def main() -> None:
    jobs = scrape_jobs()
    save_to_csv(jobs)
    print(f"Saved {len(jobs)} jobs to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()

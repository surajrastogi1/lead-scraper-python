from scraper.crawler import load_page
from scraper.driver import get_driver
from scraper.extractor import extract_contacts

import pandas as pd

def main():

    with open("input/website.txt","r") as f:
        websites = [line.strip() for line in f if line.strip()]

        driver = get_driver(headless=False)
        all_data = []

    for site in websites:
        print(f"Processing = {site}")

        html = load_page(driver,site)

        emails,phones = extract_contacts(html)

        for email in emails:
            all_data.append({
                "website" : site,
                "phone" : "",
                "email" : email
            })

        for phone in phones:
            all_data.append({
                "website" : site,
                "phone" : phone,
                "email" : ""
            })

    df = pd.DataFrame(all_data)
    df.to_csv("output/leads.csv",index=False)

    print("✅ Scraping completed. Data saved to output/leads.csv")

    driver.quit()

if __name__ == "__main__":
    main()
# 🚀 Lead Scraper Tool

Built as part of my learning + freelancing journey.

A Python-based tool to scrape **emails and phone numbers** from websites and clean them for real-world usage.

---

## 🔥 Features

- 🌐 Scrape websites using Selenium
- 📧 Extract emails using Regex
- 📞 Extract and validate phone numbers (India-focused)
- 🧹 Clean invalid and duplicate data
- 📊 Export results to CSV

---

## 🧠 Tech Stack

- Python
- Selenium
- Pandas
- Regex (re)

---

## 📁 Project Structure

lead_scraper/
│
├── scraper/
│   ├── driver.py        # Browser setup
│   ├── crawler.py       # Load web pages
│   ├── extractor.py     # Extract & clean data
│
├── input/
│   └── websites.txt     # List of websites
│
├── output/
│   └── leads.csv        # Output file
│
├── main.py              # Main pipeline
├── requirements.txt
└── README.md

---

## ⚙️ How to Run

### 1. Clone the repository

git clone https://github.com/your-username/lead-scraper-python.git  
cd lead-scraper-python

### 2. Install dependencies

pip install -r requirements.txt

### 3. Add websites

Open file:  
input/websites.txt

Example:
https://example.com  
https://quotes.toscrape.com  

### 4. Run the scraper

python main.py

---

## 📊 Output

The tool generates:

output/leads.csv

Columns:
- website
- email
- phone

---

## 💡 Example Use Cases

- Lead generation
- Market research
- Data scraping projects
- Freelancing tasks

---

## ⚠️ Limitations

- Some websites block scraping
- Data may require additional cleaning
- Works on publicly available pages only

---

## 👨‍💻 Author

Suraj Rastogi

---

## ⭐ Support

If you found this useful, consider giving it a ⭐ on GitHub!
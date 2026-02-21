# 📡 IoT Research Data Scraper (1,500+ Records)

## 📝 Project Overview
This project is a high-performance web scraper developed in Python to collect academic research data related to **Internet of Things (IoT)**. [cite_start]It is designed to meet the requirements of the **TP01: Python Web Scraping Case-study**[cite: 1].

[cite_start]The scraper targets **arXiv.org**, a prestigious educational and scientific repository, to ensure data quality and avoid common scraping protections found on commercial sites[cite: 12].

## 🚀 Key Features
* [cite_start]**Source Code Visualization**: Displays the raw HTML source code of the target page on the screen upon execution[cite: 10].
* **IoT Focused**: Specifically filters and extracts research papers related to the Internet of Things (IoT).
* **Large Scale Extraction**: Successfully extracts and processes over **1,500 records** using pagination logic.
* [cite_start]**Automated Parsing**: Utilizes **BeautifulSoup** to parse complex HTML structures[cite: 6, 11].
* [cite_start]**Professional Storage**: Exports the final dataset into a structured **CSV file** using **Pandas**[cite: 7, 11].

## 🛠️ Technical Requirements
The project is built using the following stack:
* [cite_start]**Python 3.x** [cite: 4]
* [cite_start]**Requests**: To load and fetch web page content[cite: 5, 9].
* [cite_start]**BeautifulSoup4**: To parse and extract data from the HTML source[cite: 6, 11].
* [cite_start]**Pandas**: For advanced data management and CSV generation[cite: 7, 11].

## 📂 Project Structure
```text
iot_scraper_project/
│
├── main.py                # Single consolidated script containing all logic
├── requirements.txt       # Necessary libraries for the project
└── iot_research_1500.csv  # The final dataset (Generated after execution)
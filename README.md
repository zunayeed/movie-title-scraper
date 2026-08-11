# Movie Title Scraper

A lightweight Python script that uses **BeautifulSoup** to parse HTML data, extract movie titles along with their rank and release year, and save them in reverse order to a text file.

## Features

* **HTML Parsing:** Extracts targeted headings from BeautifulSoup elements.
* **Filtering:** Targets movie titles containing rank and release year while ignoring irrelevant tags.
* **Reverse Formatting:** Saves extracted titles from last to first (chronological rank order) into `movies.txt`.

## Prerequisites

Make sure you have Python 3.x installed along with the required library:

```bash
pip install beautifulsoup4
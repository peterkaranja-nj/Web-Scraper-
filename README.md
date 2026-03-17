#  Advanced Python Web Scraper

##  Overview

This project is a professional-grade web scraping tool built using Python. It allows users to extract meaningful data from websites, including headings, links, and paragraphs, and save the results to a file for further analysis.

---

##  Features

*  Scrape any valid website URL
*  Extract structured data:

  * Headings (`h1`, `h2`, `h3`)
  * Hyperlinks (`<a>` tags)
  * Paragraphs (`<p>` tags)
*  Save extracted data to a text file
*  GUI interface for user-friendly interaction
*  Error handling for invalid URLs and network issues
*  Automatic URL correction (adds `https://` if missing)

---

##  Technologies Used

* Python 3
* requests (HTTP requests)
* BeautifulSoup (HTML parsing)
* Tkinter (GUI development)

---

##  How to Run

### 1. Clone the Repository

```
git clone https://github.com/your-username/web-scraper.git
cd web-scraper
```

### 2. Install Dependencies

```
pip install requests beautifulsoup4
```

### 3. Run GUI Version

```
python web_scraper.py
```


## Limitations

* Only supports static HTML (no JavaScript rendering)
* Some websites may block scraping requests
* Does not handle authentication-protected pages

---


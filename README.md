# TimesOfMaltaSentimentAnalysis

A Python project that scrapes headlines from the Times of Malta national news section and performs sentiment analysis to determine whether the overall tone of the news is positive, negative, or neutral.

This project was developed as part of the **Project unit** for the Advanced Diploma in IT (Software Development).

---

## Features

* Scrapes the latest national news headlines using **Selenium** and **BeautifulSoup**
* Cleans and preprocesses text using **NLTK**
* Performs sentiment analysis using **VADER Sentiment**
* Exports results to a **CSV file**
* Generates a **pie chart** showing the distribution of positive, neutral, and negative headlines

---

## Technologies Used

* Python
* Selenium
* BeautifulSoup (bs4)
* NLTK
* VaderSentiment
* Matplotlib
* CSV (standard library)

---

## How It Works

1. The program launches a headless Chrome browser using Selenium.
2. It navigates to the Times of Malta national news page.
3. Headlines are extracted and cleaned through tokenization and stopword removal.
4. Each headline is analyzed using VADER to determine sentiment scores.
5. The results are:

   * saved to a CSV file
   * visualised as a pie chart image

---

## Project Structure

```
TimesOfMaltaSentimentAnalysis/
│
├── main.py
├── sentiment_analysis.csv      # generated after running
├── sentiment_pie.png           # generated after running
└── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/FazDeb/TimesOfMaltaSentimentAnalysis.git
cd TimesOfMaltaSentimentAnalysis
```

### 2. Install required Python packages

```bash
pip install nltk vaderSentiment selenium beautifulsoup4 matplotlib webdriver-manager
```

---

## Running the Project

Run the script from the command line:

```bash
python main.py
```

The program will:

* scrape the latest headlines
* analyze their sentiment
* generate:

  * `sentiment_analysis.csv`
  * `sentiment_pie.png`

---

## Output

### CSV File

The CSV file contains:

* headline text
* negative score
* neutral score
* positive score
* final sentiment classification

### Pie Chart

The pie chart shows the percentage of:

* positive headlines
* neutral headlines
* negative headlines

---

## Notes

* The scraper relies on the current structure of the Times of Malta website.
  If the site layout changes, the scraper may need to be updated.
* The project uses a **headless browser**, so no Chrome window will appear during execution.

---

## Author

**Alexander Debono**  
GitHub: https://github.com/FazDeb

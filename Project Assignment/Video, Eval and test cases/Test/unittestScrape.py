import nltk  
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from bs4 import BeautifulSoup

nltk.download('punkt')
nltk.download('stopwords')

#functions needed for tests

def preprocess_text(headlines):
    #POV: cleaning text 
    stop_words = set(stopwords.words('english'))  # L stopwords
    processed = [] # create array to store
    for headline in headlines:
        tokens = word_tokenize(headline.lower())  # split into words, make lowercase
        filtered = [word for word in tokens if word.isalpha() and word not in stop_words]  # keep only letters, remove stopwords
        processed.append(' '.join(filtered))  # join words back into string
    return processed

def sentiment_analysis(headlines):
    #POV: you use VADER for text analysis
    analyzer = SentimentIntensityAnalyzer()  # setup sentiment tool
    results = []
    
    for headline in headlines:
        vs = analyzer.polarity_scores(headline)  # get sentiment scores
        
        #  If pos largest, if neg largest, else newt 
        if vs['pos'] > vs['neg'] and vs['pos'] > vs['neu']:
            sentiment = "positive"
        elif vs['neg'] > vs['pos'] and vs['neg'] > vs['neu']:
            sentiment = "negative"
        else:
            sentiment = "neutral"
            
        results.append({  # store headline, scores and total sentiment
            'headline': headline,
            'negative': vs['neg'],
            'neutral': vs['neu'],
            'positive': vs['pos'],
            'sentiment': sentiment
        })
    
    return results


#TEST CASES

import unittest

class TestNewsSentimentAnalysis(unittest.TestCase):
    
    def test_preprocess_normal_text(self):
        #Sample text test
        self.assertEqual(
            preprocess_text(["The quick brown fox jumps over the lazy dog!"]),
            ["quick brown fox jumps lazy dog"]
        )
    
    def test_preprocess_empty_string(self):
        #Test mpty
        self.assertEqual(
            preprocess_text([""]),
            [""]
        )
    
    def test_sentiment_positive(self):
        #Test good
        results = sentiment_analysis(["I love this amazing day!"])
        self.assertEqual(results[0]['sentiment'], "positive")
        self.assertGreater(results[0]['positive'], results[0]['negative'])
    
    def test_sentiment_empty(self):
        #Test empt
        results = sentiment_analysis([""])
        self.assertEqual(results[0]['sentiment'], "neutral")


    def test_scrape(self):
        #Test Scrape with mock html
        mock_html = """
        <a class="li-ListingArticles_sub"><h3>Test Headline 1</h3></a>
        <a class="li-ListingArticles_sub"><h3>Test Headline 2</h3></a>
        """
        soup = BeautifulSoup(mock_html, 'html.parser')
        articles = soup.find_all("a", class_="li-ListingArticles_sub")
        result = [article.find("h3").get_text(strip=True) for article in articles if article.find("h3")]
        self.assertEqual(len(result), 2) #expecting 2 healdines
    
    def test_empty_scrape(self):
        #MTY scrape
        mock_html = "<html></html>"
        soup = BeautifulSoup(mock_html, 'html.parser')
        articles = soup.find_all("a", class_="li-ListingArticles_sub")
        result = [article.find("h3").get_text(strip=True) for article in articles if article.find("h3")]
        self.assertEqual(len(result), 0)

    # Text Pre-Processing Tests
    def test_preprocess_removes_stopwords(self):
        #Remove Stop words
        self.assertEqual(
            preprocess_text(["This is a test sentence"]),
            ["test sentence"]
        )
    
    def test_preprocess_cases(self):
        #case sensitivity 
        self.assertEqual(
            preprocess_text(["UPPER CASE lower case"]),
            ["upper case lower case"]
        )

    # Result Production Tests
    def test_result_structure(self):
        #Test output structure
        results = sentiment_analysis(["Test headline"])
        self.assertIn('headline', results[0])
        self.assertIn('sentiment', results[0])
        self.assertIn('positive', results[0])
    
    def test_result_values(self):
        #Test output values
        results = sentiment_analysis(["Another test"])
        self.assertTrue(0 <= results[0]['positive'] <= 1)
        self.assertTrue(0 <= results[0]['negative'] <= 1)
        self.assertTrue(0 <= results[0]['neutral'] <= 1)

if __name__ == '__main__':
    unittest.main()
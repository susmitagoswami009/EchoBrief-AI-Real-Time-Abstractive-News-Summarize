import requests
from bs4 import BeautifulSoup

def fetch_news_links():
    # Targeting BBC Tech news
    url = "https://www.bbc.com/news/technology"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    links = []
    # Finding article links (this might need updates if BBC changes their site)
    for a in soup.find_all('a', href=True):
        if "/news/technology-" in a['href']:
            full_url = "https://www.bbc.com" + a['href']
            if full_url not in links:
                links.append(full_url)
    return links[:5] # Return top 5 articles

def get_article_text(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    # Combine all paragraph text
    paragraphs = soup.find_all('p')
    text = " ".join([p.get_text() for p in paragraphs])
    return text
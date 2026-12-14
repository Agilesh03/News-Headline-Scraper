# The Hindu headline scraper

Python internship task 3 collects up to ten distinct headlines from https://www.thehindu.com/ in homepage HTML order. The included headlines.txt is a sample from a successful run. Homepage content can change or be cached.

## Windows and VS Code

Open the extracted Task3 folder in VS Code. Select Terminal > New Terminal and run these commands with Python 3 installed.

```powershell
python -m pip install -r requirements.txt
python scraper.py
```

Open headlines.txt beside scraper.py to see the results. Each successful run replaces the previous list. No API key is required.

## How it works

Requests downloads the public homepage. BeautifulSoup selects links inside h2 and h3 elements with the title class. The script removes repeated whitespace, skips duplicate headlines and writes numbered lines in UTF-8.

If the request fails or no titles match, the script reports the error and keeps the previous output. Check the network connection and site layout. Respect the publisher's access restrictions and avoid frequent requests.

import requests 
import re
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup 

def countHTMLTags():
    # <h1> to <h6> tag count
    headingTags = ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']
    findHeaderTags = soup.find_all(headingTags)
    countHeaderTag = 0
    for x in findHeaderTags:
        countHeaderTag += 1
    print("Number of header tag(<h1> to <h6>): ", countHeaderTag)

    # <a> tag count
    findATags = soup.find_all('a')
    countATag = 0
    for x in findATags:
        countATag += 1
    print("Number of <a> tag: ", countATag)

    # <p> tag count
    findPTags = soup.find_all('p')
    countPTag = 0
    for x in findPTags:
        countPTag += 1
    print("Number of <p> tags: ", countPTag)
    return countHeaderTag, countATag, countPTag

def countWords(text):
    words = re.findall(r'\b\w+\b', text)
    totalLength = len(words)
    freqList = []

    for i in range(totalLength):
        frequency = 0 
        for j in range(totalLength):
            if words[j] == words[i]:
                frequency += 1
        alreadyExists = False
        for pair in freqList:
            if pair[0] == words[i]:
                alreadyExists = True
                break
        if not alreadyExists:
            freqList.append((words[i], frequency))

    freqList.sort(key=lambda x: x[1], reverse=True)
    print("Top 5 most frequent words:")
    for i in range(min(5, len(freqList))):
        print(freqList[i][0], ":", freqList[i][1])

def keywordSearch():
    text = soup.get_text().lower()
    keyword = input("Enter a keyword: ").lower()
    words = re.findall(r'\b\w+\b', text)
    count = 0

    for word in words:
        if word == keyword:
            count += 1

    print(f'The word "{keyword}" appears {count} times in the webpage.')

def longestParagraph():
    paragraphs = soup.find_all('p')
    maxWords = 0
    longestPara = ""

    for p in paragraphs:
        text = p.get_text().strip()
        words = re.findall(r'\b\w+\b', text)
        if len(words) < 5:
            continue
        if len(words) > maxWords:
            maxWords = len(words)
            longestPara = text

    print("Longest paragraph:\n")
    print(longestPara)
    print("\nWord count:", maxWords)


url = "https://en.wikipedia.org/wiki/University_of_Calgary" 
headers = { 
    "User-Agent": "lab07-web-analyzer" 
} 
try: 
    response = requests.get(url, headers=headers) 
    response.raise_for_status()  # Ensures the request was successful 
    soup = BeautifulSoup(response.text, 'html.parser') 
    print(f"Successfully fetched content from {url}")
    print(soup.prettify())

    # Counts no.of tags
    headings_count, links_count, paragraphs_count = countHTMLTags()

    # Extracting text from webpage
    extractText = (soup.get_text()).lower()

    countWords(extractText)
    keywordSearch()
    longestParagraph()

    labels = ['Headings', 'Links', 'Paragraphs']
    values = [headings_count, links_count, paragraphs_count]
    plt.bar(labels, values)
    plt.title('Group 23')
    plt.ylabel('Count')
    plt.show()

except Exception as e: 
    print(f"Error fetching content: {e}")



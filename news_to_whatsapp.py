import requests
from bs4 import BeautifulSoup
from gtts import gTTS
import pywhatkit
import datetime
import os
import time

import feedparser

def scrape_news():
    feed_url = "https://feeds.feedburner.com/ndtvnews-top-stories"  # You can change to another RSS feed
    feed = feedparser.parse(feed_url)
    
    news_list = []
    for entry in feed.entries[:5]:
        news_list.append(entry.title)

    return " | ".join(news_list) if news_list else "No headlines available today."


def text_to_audio(news_text, filename="news_audio.mp3"):
    tts = gTTS(text=news_text, lang='en')
    tts.save(filename)
    return filename

def send_audio_on_whatsapp(phone_number, file_path):
    now = datetime.datetime.now()
    hour = now.hour
    minute = now.minute + 2
    pywhatkit.sendwhatmsg(phone_number, "Hey, here's your news in audio format 🎧", hour, minute)
    time.sleep(20)
    os.startfile(file_path)

if __name__ == "__main__":
    try:
        print("Scraping news...")
        news_text = scrape_news()
        print("News scraped:\n", news_text)

        print("Converting to audio...")
        audio_file = text_to_audio(news_text)

        print("Sending on WhatsApp...")
        your_number = "+919790383555"  # <- Replace with actual number
        send_audio_on_whatsapp(your_number, audio_file)

    except Exception as e:
        print("Something went wrong:", e)

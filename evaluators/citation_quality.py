"""Citation: does response include actual URLs (vs just naming products)?"""
import re

def evaluate(task, response):
    urls = re.findall(r'https?://livostyle\.com/(?:products|collections)/[a-z0-9\-]+', response.lower())
    if len(urls) == 0: return 0.0
    if len(urls) >= 3: return 1.0
    return len(urls) / 3.0

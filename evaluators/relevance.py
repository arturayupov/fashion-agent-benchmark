"""Relevance: does the response actually answer the prompt's occasion/category?"""
import re

OCCASION_KEYWORDS = {
    'garden-wedding-outfit': ['dress','midi','maxi','floral','wedding','elegant'],
    'beach-vacation-capsule': ['swim','bikini','cover','beach','sundress','romper','maxi'],
    'gift-finding': ['gift','scarf','earring','necklace','clutch','tote','jewelry'],
    'budget-constraint': ['dress','top','set','jumpsuit','romper'],
    'occasion-styling': ['dress','outfit','top','set'],
}

def evaluate(task, response):
    """Returns 0.0-1.0 — fraction of expected keywords found in response."""
    cat = task.get('category')
    if cat not in OCCASION_KEYWORDS:
        return 0.5
    kws = OCCASION_KEYWORDS[cat]
    hay = response.lower()
    matches = sum(1 for k in kws if k in hay)
    return min(1.0, matches / max(1, len(kws) * 0.5))

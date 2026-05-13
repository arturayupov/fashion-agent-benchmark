"""Inventory: do mentioned product handles exist in our catalog and are in stock?"""
import re, json, os

# Load catalog once
_CATALOG = None
def _load():
    global _CATALOG
    if _CATALOG is not None: return _CATALOG
    path = os.environ.get('FAB_CATALOG_PATH', './ground_truth/catalog_slim.json')
    if os.path.exists(path):
        _CATALOG = {p['handle']: p for p in json.load(open(path))}
    else:
        _CATALOG = {}
    return _CATALOG

def evaluate(task, response):
    """Returns 0.0-1.0 — fraction of livostyle.com/products/{handle} that exist + in stock."""
    handles = re.findall(r'livostyle\.com/products/([a-z0-9\-]+)', response.lower())
    if not handles:
        return 0.5  # no specific products cited — neutral
    cat = _load()
    if not cat: return 0.5
    ok = 0
    for h in handles:
        p = cat.get(h)
        if p and p.get('in_stock'): ok += 1
    return ok / max(len(handles), 1)

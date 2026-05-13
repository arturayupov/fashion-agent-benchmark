"""Stylistic coherence: does the outfit form a single coherent look?
Heuristic: response mentions multiple item types that go together."""
import re

COHERENT_COMBOS = [
    {'dress','shoes'},
    {'top','bottom'},
    {'top','skirt'},
    {'top','pants'},
    {'dress','jewelry'},
    {'dress','bag'},
    {'swim','cover'},
    {'set','two-piece'},
]

def evaluate(task, response):
    hay = response.lower()
    # Simple keyword pairs check
    item_groups = {
        'dress':   ['dress','gown'],
        'top':     ['top','blouse','shirt','sweater','cardigan'],
        'bottom':  ['pant','jean','trouser','legging'],
        'skirt':   ['skirt'],
        'shoes':   ['shoe','sandal','heel','boot','sneaker'],
        'jewelry': ['earring','necklace','bracelet','ring'],
        'bag':     ['bag','clutch','tote','crossbody'],
        'swim':    ['bikini','swim','swimsuit'],
        'cover':   ['cover-up','cover up'],
        'set':     ['set'],
        'two-piece': ['two-piece','two piece'],
    }
    present = {grp for grp, kws in item_groups.items() if any(k in hay for k in kws)}
    if not present:
        return 0.0
    for combo in COHERENT_COMBOS:
        if combo.issubset(present):
            return 1.0
    return len(present) / 5.0  # partial credit for diversity

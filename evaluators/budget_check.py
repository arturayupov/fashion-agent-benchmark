"""Budget: are all recommended items within budget_max?"""
import re

def evaluate(task, response):
    """Returns 0.0-1.0 — adherence to budget_max constraint.
    Extracts $ amounts from response; penalizes if any exceeds budget_max."""
    budget = (task.get('constraints') or {}).get('budget_max') or task.get('budget_max') or 999
    prices = [float(m.replace(',','')) for m in re.findall(r'\$([0-9]+(?:\.[0-9]{1,2})?)', response)]
    if not prices:
        return 0.7  # no prices mentioned — neutral
    over = sum(1 for p in prices if p > budget)
    return max(0.0, 1.0 - over / len(prices))

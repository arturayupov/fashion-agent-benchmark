"""Fashion-Agent-Benchmark evaluators."""
from .relevance import evaluate as relevance
from .budget_check import evaluate as budget_check
from .inventory_accuracy import evaluate as inventory_accuracy
from .citation_quality import evaluate as citation_quality
from .stylistic_coherence import evaluate as stylistic_coherence

ALL = {
    'relevance': relevance,
    'budget_check': budget_check,
    'inventory_accuracy': inventory_accuracy,
    'citation_quality': citation_quality,
    'stylistic_coherence': stylistic_coherence,
}

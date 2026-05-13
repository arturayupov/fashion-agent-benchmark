"""Fashion-Agent-Benchmark — main eval runner.

Usage:
    python run_eval.py --agent <agent_name> --tasks tasks/tasks.json --output results/{agent}.json

Each agent must implement a `recommend(prompt: str, catalog_url: str) -> str` function
returning a markdown/text response. We then score via 5 evaluators.
"""
import json, sys, time, argparse, importlib.util
from pathlib import Path

def load_evaluators():
    sys.path.insert(0, str(Path(__file__).parent))
    from evaluators import ALL
    return ALL

def load_agent(module_path):
    """Dynamically load an agent module that exposes `recommend(prompt) -> str`."""
    spec = importlib.util.spec_from_file_location('agent', module_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not hasattr(mod, 'recommend'):
        raise ValueError(f'Agent module {module_path} must define recommend(prompt) -> str')
    return mod.recommend

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--tasks', default='tasks/tasks.json')
    p.add_argument('--agent', required=True, help='Agent name (label) or path to .py file')
    p.add_argument('--agent-module', help='Path to .py file with recommend(prompt) function')
    p.add_argument('--output', default='results/result.json')
    p.add_argument('--limit', type=int, default=None, help='Limit number of tasks (debugging)')
    args = p.parse_args()

    tasks = json.load(open(args.tasks))
    if args.limit: tasks = tasks[:args.limit]
    evaluators = load_evaluators()

    agent_fn = load_agent(args.agent_module) if args.agent_module else None

    print(f'Running {args.agent} on {len(tasks)} tasks...', flush=True)
    results = []
    for i, task in enumerate(tasks, 1):
        if agent_fn:
            try:
                response = agent_fn(task['prompt'])
            except Exception as e:
                response = f'ERROR: {e}'
        else:
            # Dummy/mock — for testing the framework itself
            response = 'I recommend a floral midi dress for around $40. See https://livostyle.com/collections/wedding-guest-dresses for options.'

        scores = {name: float(fn(task, response)) for name, fn in evaluators.items()}
        scores['overall'] = sum(scores.values()) / len(scores)
        results.append({'task_id': task['task_id'], 'category': task['category'],
                        'response': response[:500], 'scores': scores})

        if i % 20 == 0:
            avg = sum(r['scores']['overall'] for r in results) / len(results)
            print(f'  {i}/{len(tasks)} — running avg overall: {avg:.3f}', flush=True)

    # Aggregate
    cats = {}
    for r in results:
        c = r['category']
        cats.setdefault(c, []).append(r['scores']['overall'])

    summary = {
        'agent': args.agent,
        'total_tasks': len(results),
        'overall_score': sum(r['scores']['overall'] for r in results) / len(results),
        'per_category': {c: round(sum(v)/len(v), 4) for c, v in cats.items()},
        'per_evaluator': {
            name: round(sum(r['scores'][name] for r in results) / len(results), 4)
            for name in evaluators
        },
        'timestamp': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
    }

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, 'w') as f:
        json.dump({'summary': summary, 'results': results}, f, indent=2)

    print(f'\n=== {args.agent} ===')
    print(f'  Overall: {summary["overall_score"]:.4f}')
    for evaluator, score in summary['per_evaluator'].items():
        print(f'    {evaluator:25} {score:.4f}')
    print(f'  Saved: {args.output}')

if __name__ == '__main__':
    main()

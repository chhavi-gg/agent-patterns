# Agent Patterns

![Five shapes: chain, router, parallel, manager and reviewer](docs/cover.jpg)

Most AI systems are built from five shapes. Here is each one in a short Python file you can run, with nothing to install.

| Before you start | |
| --- | --- |
| **Who it's for** | People who built one agent and are not sure how to grow it |
| **Know first** | Simple Python and [Agent From Scratch](https://github.com/chhavi-gg/agent-from-scratch) |
| **Why it matters** | Choosing the wrong shape makes an AI system slow, costly and hard to fix |
| **At the end** | You can pick the simplest shape that solves your problem, and say why |
| **Time and cost** | About 2 hours, free with the prepared replies |

| Pattern | Use it when | File |
| --- | --- | --- |
| **Chain** | The steps are always the same | [1_chain.py](1_chain.py) |
| **Router** | Different requests need different instructions | [2_router.py](2_router.py) |
| **Parallel** | The parts don't depend on each other | [3_parallel.py](3_parallel.py) |
| **Manager** | You can't know the parts in advance | [4_manager.py](4_manager.py) |
| **Reviewer** | You can say clearly what "good" means | [5_reviewer.py](5_reviewer.py) |

```bash
python 5_reviewer.py
```

```text
  draft: Come and join our truly amazing coding club where you will learn so many new things!
  fix:   It has 16 words. The limit is 12. Remove the exclamation marks.
  draft: Join our coding club and build your first app!
  fix:   Remove the exclamation marks.
Final: Join our coding club and build your first app.
```

Without a key, each file uses prepared replies so you can follow the shape. Set `GEMINI_API_KEY` ([get one here](https://aistudio.google.com/apikey)) to use a real model.

## Which one first?

Start with one good prompt. If that isn't enough, try a chain. Add more agents last: each one adds cost, waiting time and new ways to go wrong.

## Three ideas to try

- **Easy:** Change the limit in the reviewer file and watch the drafts change.
- **Medium:** Build a router for the five questions people ask you most.
- **Harder:** Solve one task with a single prompt and with a manager. Compare the time, cost and quality.

## Where this is used at work

Teams argue about this choice when they design AI products. Being able to say "one prompt is enough here" is a useful skill.

## Next step

Find out whether your design is really better with [Agent Evals](https://github.com/chhavi-gg/agent-evals), or see the whole route in [the AI path](https://github.com/chhavi-gg/agentic-ai-learning-path).

## Check your changes

```bash
python -m unittest
```

[MIT licence](LICENSE)

# ADR 2 · Separate candidate generation from evaluation

Accepted for local evaluation. The [original comparison](../../experiments/greenfield/DESIGN.md) considered event coverage, computational answers and portfolio experiments. Demand and discovery delay were uncertain. A fixed content pipeline would bake in a strategy before comparing it.

Keep the model responsible for proposing evidence-linked alternatives. Let deterministic checks select, wait or reject. The computational answer lab remains a simulation. The application tests a smaller metadata comparison and guide workflow. This limits breadth and can miss useful alternatives, but keeps a decision inspectable. Revisit specialization only when a mechanism consistently beats simpler alternatives on independent observations.

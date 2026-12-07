# Rule-breaking phase

Input: the dominant solutions and prior art found in the Market phase.
Output: 2-4 rule-breaking concepts scored on novelty, impact, feasibility.

## 1. Implicit rules

List 10-15 rules the sector takes for granted. Phrase each rule as a verifiable statement.

Examples from beverage and hair care, to adapt to the topic:
- The filling valve closes with a moving shutter.
- Sealing requires constant compression of the rubber.
- The roller rotates around a fixed axis.
- The filling seal touches the bottle mouth at every cycle.
- The gripper holds the neck with a mechanical force.
- Dosing depends on opening time or on a meter.
- Format change requires replacing parts.
- The rubber part and the plastic part are made separately and then assembled.
- Cleaning happens by disassembly or by CIP at the end of production.
- The customer buys the component; the spare part is a separate sale.

## 2. Four operators on each rule

| Operator | Question | Example |
|---|---|---|
| Invert | what if the opposite were true? | the rubber works in tension instead of compression |
| Eliminate | what if the rule disappeared? | no shutter: the fluid itself closes (surface tension, magnetic field on a loaded fluid, capillary geometry) |
| Exaggerate | ×10 or ×0.1 on a parameter | cycle 10 times faster: what breaks first? |
| Move | upstream, downstream, into another component, into the process, into the business model | sealing moves from the component to the bottle; the roller becomes a service with guaranteed cycles |

Write one line for each rule-operator pair. Discard at once the pairs with no physical mechanism.

## 3. First principles

1. Write the function with a verb and a physical object ("hold 0.3 bar of CO2 for 2 s", "transmit 40 N without slip").
2. Compute the physical limit of the function (minimum energy, minimum force, minimum time).
3. Measure the distance between the current solution and the limit. Where the distance is large, rule-breaking pays most.

## 4. Cross-sector functional search

- Search for the function, not the product: "dynamic seal on a rotating surface" instead of "filler roller".
- Explore IPC classes of other sectors (medical, aerospace, semiconductors, robotics). See `patents.md`.
- Report each analogy with: source, principle, adaptation, main obstacle.

## 5. Agent lenses (agent mode)

Launch one agent per lens, with the framed problem, the implicit rules and the available resources. Each agent delivers at most 3 concepts.

- **Physics lens**: first principles and limits.
- **Cross-sector lens**: analogies from other sectors and patents from other classes.
- **Elimination lens**: trimming and ideal result.
- **Process lens**: shapes made possible by processes available today.

Base prompt for each agent:

```
You are an expert in <lens>. You receive a technical problem, the implicit rules of the sector and the available resources.
Propose at most 3 concepts that violate at least one implicit rule.
For each concept: rule violated, physical principle, scheme in words, material and process, main obstacle, minimum test to verify it.
Discard concepts that need technologies not available today or outside the stated resources.
```

Without agents: apply the four lenses in sequence in this conversation, one section per lens.

## 6. Feasibility filter

Each concept goes through five questions. A "no" on process or material excludes it; the others lower the score.
1. Process available among the project resources?
2. Material available and certifiable (food or cosmetic contact when needed)?
3. Prototype feasible within the project timing?
4. Part cost compatible with the target?
5. Verifiable with a buildable test bench?

## 7. Scores

| Criterion | Scale | Meaning |
|---|---|---|
| Novelty | 1-10 | distance from known prior art |
| Impact | 1-10 | gain on the weighted framing criteria |
| Feasibility | 1-10 | filter outcome, timing and costs |

Concepts with feasibility ≥ 6 move to design. If no rule-breaking concept reaches 6, bring the best one into design and state what it lacks to become feasible.

## 8. Anti-regression

The best rule-breaking concept enters design and faces a full jury cycle. The jury can reject it only with a blocking objection and a resolving test that failed or cannot be run.

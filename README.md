# Engineering skills for Claude

Six Claude skills that bring industrial design methods into Claude: phased design with expert teams and critical juries, blind independent review, TRIZ, verified calculations and axisymmetric FEM.

Most Claude skills target software developers. These target mechanical engineers who design machines, components and test benches.

## Why

I am a mechanical engineer with 20 years in product design and R&D for beverage and hair-care filling lines, test benches and retrofits of existing machines, and the inventor of 7 patents. I built these skills for my own consulting work and use them every day on industrial projects. Client confidentiality keeps those projects private; the methods are public here.

## The skills

| Skill | Trigger | What it does |
|---|---|---|
| [design-jury-method](skills/design-jury-method/SKILL.md) | message starts with `Project <name>` | Six phases (framing, brainstorming, market, design, finalization, marketing). An expert team produces each phase, a jury attacks it, counter-guards answer, at most 3 solutions survive. |
| [design-method-evo](skills/design-method-evo/SKILL.md) | `Project evo <name>` | Eight phases. Adds visionaries, a rule-breaking phase, a calculation chain from order of magnitude to FEM, a final report by audience, and consumption control with optional parallel agents. |
| [critical-jury](skills/critical-jury/SKILL.md) | "jury" | 4-6 jurors plus a devil's advocate. Every objection must name a failure mechanism or a cost, with severity and the test that would settle it. |
| [blind-jury](skills/blind-jury/SKILL.md) | "blind jury" | An independent agent reviews only the result, without the reasoning, and recalculates the critical numbers. |
| [triz-inventive](skills/triz-inventive/SKILL.md) | a technical contradiction | Ideal final result, contradictions, 40 principles, resources, 6-10 concepts with patent analogues. |
| [verified-engineering-calc](skills/verified-engineering-calc/SKILL.md) | any mechanical calculation | Python with units plus an independent Wolfram check, standards, safety factor, ±10% sensitivity, one-line verdict. |

## FEM tool

`skills/design-method-evo/scripts/fem_axisymmetric.py` runs axisymmetric FEM in the Claude sandbox with scikit-fem: linear elastic and compressible neo-Hookean at large strain. Self-test against exact solutions:

| Case | FEM | Exact |
|---|---|---|
| Lamé thick cylinder, inner u_r | 0.9079 µm | 0.9079 µm |
| Neo-Hookean disc, 30% compression, force | 681.63 N | 681.63 N |

```
pip install scikit-fem scipy
python fem_axisymmetric.py --collaudo
```

Code comments are in Italian; translation is on the roadmap.

## Example

[Compression spring check](examples/verified-calc-compression-spring.md) with `verified-engineering-calc`: Python and Wolfram agree on spring rate and stress within 0.01%.

## Install

- **Claude apps**: zip one skill folder and upload it in Settings → Capabilities → Skills.
- **Claude Code**: copy the skill folders into `~/.claude/skills/`.

The skills work best together: the design methods call critical-jury, blind-jury, triz-inventive and verified-engineering-calc. Wolfram and Canva connectors are optional.

## Roadmap

- More worked examples (seal compression, roller stiffness, test bench sizing)
- Mixed u-p formulation for nearly incompressible rubbers
- English comments in the FEM script
- GeneraTavola: a SolidWorks macro that generates dimensioned drawings from a part

## Contributing

Issues and pull requests are welcome, in English or Italian. Engineers from other sectors can extend the expert bench and the IPC class table.

## License

MIT

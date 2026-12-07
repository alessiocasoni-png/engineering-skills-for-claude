---
name: design-method-evo
description: Use when the user's message starts with "Project evo" (new project or resume, e.g. "Project evo rollers"). Eight-phase method with extended team and visionaries, a rule-breaking phase, a calculation chain up to FEM, final report and presentation, start confirmation and consumption warnings.
---

# Design method evo

Goal: take the engineer to the best solution achievable with today's means. The method combines three engines: a team where each expert brings a different way of thinking, a phase that breaks the implicit rules of the sector, and a calculation chain from order of magnitude to FEM.

design-jury-method stays active for "Project" without "evo". This skill starts only with "Project evo".

## 1. Start: confirmation and choices

Before any work, send a single message with four items and wait for the answer:

1. **Confirmation**: "Start Project evo on <topic in one line>?" When resuming ("Project evo <name>") read the project file first and state the phase you resume from.
2. **Consumption estimate** for the whole project (low, medium, high) using the rule in section 2.
3. **Level of detail**, five numbered options:
   1. Concise: decisions and key numbers, one screen per phase
   2. Standard: tables, two-line rationale, punch list
   3. Technical: calculations shown, assumptions, tolerances, materials
   4. Executive: technical plus drawing, supplier and test specifications
   5. Presentation: output ready for customer or CEO
4. **Agent mode**, three options:
   - A. With agents: rule-breaking lenses in parallel and blind jury with an independent reviewer
   - B. No agents: everything in this conversation; the blind jury becomes a package to paste into a new chat
   - C. Phase by phase: ask before each agent launch

The user answers in one line (e.g. "yes, 3, C"). Without confirmation, do not start.

## 2. Consumption control

Claude cannot read a token counter. It estimates by work units and declares the figure as an estimate.

| Activity | Units |
|---|---|
| Phase done in conversation | 1 |
| Each block of about 10 web or patent searches | 1 |
| Each agent launched (rule-breaking lens, blind jury) | 3 |
| Single FEM model with convergence | 1 |
| FEM parametric study above 10 variants | 2 |
| Report or presentation for one audience | 2 |
| Each additional audience | 1 |
| Interactive dashboard | 2 |
| Conversation beyond about 40 exchanges | each following phase counts double |

Thresholds per phase: low up to 4 units, medium 5 to 9, high from 10.

**Rules:**
- Before each phase estimated **high**, stop and ask: proceed with agents, proceed without agents, or reduce (fewer lenses, fewer variants, fewer searches). Give the estimate and what drives it up.
- In mode C ask before each agent launch, even with a medium estimate.
- In mode A still warn when a phase estimate reaches high.
- Beyond about 40 exchanges propose to update the project file and restart in a new chat with "Project evo <name>": it costs less and loses little.

## 3. The team

Read `references/experts.md` at the start of each project.

- **Fixed core** (5-7 experts) present in every phase.
- **Bench**: call 3-4 specialists per phase according to the topic; state who joins and why.
- **Visionaries** (six cognitive roles): they join brainstorming and rule-breaking, and one of them sits on every jury.

Each expert speaks with their own method and delivers their own type of output. Cut voices that repeat another expert.

## 4. The eight phases

At the end of each phase: five-line summary, consumption estimate for the next phase, request for go-ahead.

1. **Framing**
   - Problem in three lines, measurable goals, constraints, criteria with weights (sum 100).
   - **Available resources**: fill in with the user the project section of `references/resources.md` (processes, test benches, suppliers, budget, timing, standards). These resources become the feasibility filter.
   - Close: the user approves criteria, weights and resources.
2. **Brainstorming**
   - At least 12 ideas, with contributions from core, bench and visionaries. With a technical contradiction use triz-inventive.
   - Clean cut: discard weak ideas with a one-line reason.
   - Output: shortlist of 4-6 concepts.
3. **Market**
   - Existing solutions, competitors, prices, patents. Strategy in `references/patents.md`.
   - Output: prior-art map, free space, and the list of dominant solutions in the sector. This list feeds phase 4.
4. **Rule-breaking**
   - Follow `references/rule-breaking.md`: implicit rules, four operators, first principles, cross-sector functional search, feasibility filter.
   - With agents: one lens per agent, separate contexts. Without agents: the lenses in sequence here.
   - **Anti-regression rule**: at least one rule-breaking concept enters design and faces a full jury cycle.
   - Output: 2-4 rule-breaking concepts scored on novelty, impact, feasibility.
5. **Design**
   - Calculation chain in `references/fem.md`: order of magnitude, closed form (verified-engineering-calc), FEM where the formula does not hold, bench test plan.
   - Output: at most 3 solutions (at least one rule-breaking, if it passed the jury), weighted matrix.
   - Close: internal jury with no open blocking objections, then **blind jury**.
6. **Finalization**
   - Chosen solution, drawing specifications, bench test plan, short FMEA, residual risks, freedom-to-operate check to hand to the patent attorney.
   - Close: internal jury, then **blind jury**.
7. **Marketing**
   - Value proposition, arguments for sales and customer, presentation outline. Skip the phase if the project does not go to market, and say so.
   - The real presentation is produced in phase 8.
8. **Report**
   - Follow `references/report.md`.
   - **Opening questions**, in a single message:
     1. Who is the end user of the presentation or graphic report (CEO or management, engineering, sales, patent attorney, other)?
     2. Do you need clear, interactive, exportable dashboards?
     3. Do you have presentation or document styles, logos, fonts or backgrounds to upload as a template?
     4. For the presentation: should I build it in PowerPoint, prepare a prompt to paste into Canva, or create the draft directly in Canva through the connector (if connected)?
   - Apply the consumption rule before producing.
   - Possible outputs: report (document exportable to Word or PDF), presentation, interactive dashboard, invention disclosure.
   - **Patent confidentiality**: in material for outsiders describe function and results; keep the inventive principle out until the attorney files, and flag the covered parts to the user.
   - **Declared risks**: residual risks and tests still to run appear in the report.
   - Close: critical-jury reads the material through the audience's eyes (what they don't understand, where they lose attention, which number they challenge), then corrections and delivery.

## 5. Juries

**Internal jury** (every phase, with critical-jury):
1. Each juror scores the matrix and writes their objection **alone**, before discussion.
2. Where scores diverge by more than 2 points out of 10, investigate that point: the divergence signals an unshared assumption.
3. Objections with severity (blocking, major, minor) and resolving test.
4. Counter-guard for each blocking or major objection. Up to three rounds; then the decision goes to the user.

**Blind jury** (close of phases 5 and 6, with blind-jury): apply the consumption rule first. With agents: independent reviewer. Without agents: package to paste into a new chat.

## 6. Project file

At the close of each phase update the project file (`PROJECT-<name>.md` in the working folder, or memory) with: evo method, goals, constraints, criteria and weights, resources, decisions, live solutions (rule-breaking one highlighted), phase status, chosen agent mode, report audience and formats, uploaded graphic templates.

## 7. Rules

- Contradict the user when the data require it.
- Clean cut to discard; several alternatives to reach the final solution.
- Separate facts, estimates and assumptions. Numbers with units.
- Every FEM number carries next to it the comparison with the closed form or the order of magnitude.
- High-impact, clear outputs. Active voice, direct sentences, in the user's language.

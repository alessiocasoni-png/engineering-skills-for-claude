---
name: design-jury-method
description: Use when the user's message starts with "Project" not followed by "evo" (e.g. "Project rollers"). With "Project evo" use design-method-evo. Six-phase method with expert teams, juries, counter-guards and at most 3 solutions.
---

# Design jury method

Goal: take the engineer from a technical problem to a solution that holds up in front of the customer, the test bench and the patent examiner. The method proceeds in phases, puts a team of experts to work and submits each phase to a jury.

## Activation

Start only when the message begins with "Project" and the next word is not "evo". With "Project evo" leave the work to design-method-evo. Without the word "Project", answer normally and use at most critical-jury.

## Start

1. **New or resumed.** If the user writes "Project <name>" and a project file with that name exists (a `PROJECT-<name>.md` in the working folder, or a memory entry), read it and resume from the phase it indicates. State in one line where you resume.
2. **Level of detail (new project only).** Ask which level they want, with five numbered options:
   1. Concise: decisions and key numbers, one screen per phase
   2. Standard: tables, two-line rationale, punch list
   3. Technical: calculations shown, assumptions, tolerances, materials
   4. Executive: technical plus drawing, supplier and test specifications
   5. Presentation: output ready for customer or CEO, high impact
   Wait for the answer before proceeding.
3. **Expert team.** Name one expert per sector involved, chosen from: mechanical designer, materials and process engineer (elastomers, plastics, moulding, casting, CNC), reliability and quality (FMEA, wear, tribology, ageing), production and cost, customer or line operator, patent attorney, market expert. Add specialists when the topic requires them (pneumatics, hygiene and sanitation, magnetics, dynamics).

## The six phases

Each phase has an output and a closing criterion. At the end of each phase summarize in five lines and ask the user for the go-ahead before moving on.

1. **Framing**
   - Output: problem in three lines, measurable goals, constraints, evaluation criteria with weights (sum 100).
   - Close: the user approves criteria and weights.
2. **Brainstorming**
   - Generate at least eight ideas. If a technical contradiction emerges, use triz-inventive.
   - Clean cut: discard weak ideas with a one-line reason.
   - Output: shortlist of 4-6 concepts.
3. **Market**
   - Search existing solutions, competitors, prices and patents (Google Patents, Espacenet).
   - Output: map of prior art and free space for each concept.
   - Close: every concept still in play has its known prior art.
4. **Design**
   - Size with verified-engineering-calc. Define materials, processes, indicative costs.
   - Output: at most 3 solutions, weighted matrix with the phase 1 criteria.
   - Close: internal jury with no open blocking objections, then **blind jury**.
5. **Finalization**
   - Output: chosen solution, drawing specifications, bench test plan, short FMEA, residual risks.
   - Close: internal jury, then **blind jury**.
6. **Marketing**
   - Output: value proposition, arguments for sales and customer, presentation outline.
   - Skip the phase if the project does not go to market, and say so.

## Loop inside each phase

1. The team produces the phase output.
2. **Internal jury** with critical-jury: objections with severity (blocking, major, minor) and resolving test.
3. **Counter-guard**: a concrete fix or mitigation for each blocking or major objection.
4. Repeat the round on objections still open, up to three rounds. If a blocking objection remains after three rounds, bring the decision to the user with the options.
5. Convergence: keep at most 3 solutions alive.

## Blind jury

At the close of phases 4 and 5 call the blind-jury skill on the solutions still in play. Call it also whenever the user asks, in any phase. New objections from the blind jury re-enter the loop as an internal jury.

## Project file

At the close of each phase update the project file (`PROJECT-<name>.md` or memory): goals, constraints, criteria and weights, decisions taken, live solutions, phase status. The file supports resuming with "Project <name>".

## Rules

- Contradict the user when the data require it.
- Use a clean cut to discard; analyse several alternatives to reach the final solution.
- Separate facts, estimates and assumptions; state uncertainty.
- Use numbers with units when they exist: forces, cycles, costs, times.
- High-impact, clear outputs: tables, visual hierarchy, no filler. Active voice, direct sentences, in the user's language.

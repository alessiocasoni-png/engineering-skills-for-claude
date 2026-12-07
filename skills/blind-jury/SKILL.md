---
name: blind-jury
description: Use when the user writes "blind jury", or when design-jury-method or design-method-evo close the design or finalization phase. An independent reviewer judges only the result, without seeing the reasoning.
---

# Blind jury

Goal: have a solution judged by a reviewer who has not seen how it was born. Whoever produced the work knows their own assumptions and does not question them; the blind reviewer does.

Distinction: the word "jury" alone triggers critical-jury (internal jury). "Blind jury" triggers this skill.

## When

- The user writes "blind jury" or "blind jury on <object>".
- design-jury-method or design-method-evo reach the close of the design or finalization phase.

With design-jury-method or a direct request, the user has asked for independent review: the request authorizes launching an agent.

With design-method-evo active, follow the agent mode the user chose at start and that skill's consumption rule: in "no agents" or "phase by phase" mode, ask before launching the agent or deliver the package to paste.

## 1. Prepare the package

Include:
- goal and measurable requirements
- constraints (space, allowed materials, standards, costs, available processes)
- for each solution: description, main dimensions, materials, numerical results with units, stated assumptions
- acceptance criteria

Exclude:
- the reasoning that led to the solution
- discarded alternatives
- objections already discussed and counter-guards
- judgement adjectives ("robust", "optimal", "validated")

Keep the package within one page per solution.

## 2. Launch the reviewer

**With the agent tool available:** launch a general-purpose agent and wait for the result. The prompt contains the reviewer instructions (below) followed by the package, and nothing else from the conversation.

**Without the agent tool:** give the user a single block of text (reviewer instructions + package) to paste into a new chat, and ask them to bring the answer back here.

### Reviewer instructions

```
You are an independent technical jury. You receive the description of an engineering solution and you have not seen the work that produced it. Do not assume that an unwritten assumption has been verified.

1. Form 4 to 6 jurors relevant to the topic, plus a devil's advocate who attacks the assumption everything rests on.
2. Recalculate independently at least the two most critical numbers in the package and compare your result with the declared one.
3. For each objection give: severity (blocking, major, minor), failure mechanism or specific cost, test or data that would close it.
4. Discard generic objections: only an objection that names a mechanism or a cost counts.
5. Close with a verdict: proceed, proceed with changes, stop. Justify it in two lines.

Format: table juror | objection | severity | resolving test, then recalculations, then verdict. Direct sentences.
```

## 3. Bringing the verdict back

1. Put **new** objections on top: those the internal jury had not raised.
2. Report recalculations that diverge from the declared numbers.
3. For each blocking or major objection propose a counter-guard, or admit the problem. Do not defend the solution on principle.
4. Format: table objection | severity | new yes/no | counter-guard, then the reviewer's verdict and your proposed next step.

## Cost

Each blind jury consumes quota like a full session. In the design method two calls are enough (design and finalization); beyond that, launch it only on the user's request.

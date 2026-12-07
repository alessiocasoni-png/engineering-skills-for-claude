# Phase 8: Report

## 1. Opening questions

Send a single message with the four questions in SKILL.md and wait for the answer. If the user uploads material, read it before producing.

## 2. Uploaded graphic templates

From an uploaded template, extract and apply:
- logo and position
- palette (exact colour codes)
- fonts for headings and body; if the font is missing, choose the closest one and say so
- backgrounds, layout, heading hierarchy, chart and table style

Useful material: a company .potx or .pptx (master and layouts), PDF of an existing document, logo in PNG or SVG, name of a Canva brand kit.

Without templates: sober style, a palette of 2 colours plus a neutral, one sans-serif font.

## 3. Formats by audience

**CEO or management** (1 page + 5-7 slides)
1. The problem in one sentence and its cost for the customer
2. The solution in one sentence and one image
3. Three key numbers (savings, performance, time)
4. Cost and timing
5. Residual risks and how you cover them
6. The decision requested

**Engineering** (report 10-20 pages)
1. One-page summary
2. Requirements and constraints
3. Alternatives evaluated and weighted matrix
4. Chosen solution: scheme, materials, processes
5. Calculations with verification chain and FEM with convergence
6. Bench test plan and acceptance criteria
7. Short FMEA
8. Residual risks and next steps
Appendices: calculations, FEM tables, standards referenced.

**Sales** (presentation 8-12 slides)
1. The customer's problem in their words
2. The solution and the measurable gain
3. Comparison with market alternatives
4. Three typical objections with the answer
5. Supporting evidence and numbers
6. Next step to propose to the customer

**Patent attorney** (invention disclosure)
1. Technical field
2. State of the art with the closest documents
3. Technical problem solved
4. Solution and embodiments
5. Variants
6. Draft independent claim
This disclosure stays internal: it goes only to the attorney.

## 4. Tools

**PowerPoint presentation**: use the pptx skill; with an uploaded .potx or .pptx, start from its master.

**Prompt for Canva**: deliver a single block to copy, with this structure:

```
Presentation: <title>, <n> slides, 16:9 format.
Audience: <who>. Goal: <decision or action requested>.
Style: <palette with codes>, <fonts>, <backgrounds>, logo <position>. Tone: technical, essential, high contrast.

Slide 1 – <title>
Text: <max 20 words>
Visual: <suggested image, scheme or chart>

Slide 2 – …
```
Prompt rules: one message per slide, max 20 words of text, one declared visual per slide, large isolated numbers.

**Direct draft in Canva** (if the Canva connector is connected): create the design, apply the brand kit if the user names one, then share the link. The user refines in Canva.

**Report**: document exportable to Word or PDF; with an uploaded Word template, use the docx skill and start from the template.

**Interactive dashboard**: private published page with filters and comparison between solutions or FEM variants, CSV data export and PDF print. One chart per question, axes with units, no decorative effects.

## 5. Checks before delivery

- Every number carries its unit and matches the project calculations.
- The inventive principle does not appear in external material before filing.
- Residual risks and missing tests appear.
- Critical-jury through the audience's eyes: every slide passes the test "does the audience get the message in 5 seconds?".

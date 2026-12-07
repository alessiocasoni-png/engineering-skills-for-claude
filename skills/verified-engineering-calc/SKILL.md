---
name: verified-engineering-calc
description: Use for any mechanical or process calculation - sizing, strength checks, springs, seals, flow rates, vibrations. Double calculation in Python and Wolfram with explicit units and assumptions.
---

# Verified engineering calculation

Goal: deliver a numerical result the engineer can sign. Every calculation goes through two independent paths and states assumptions, sources and margins.

## Procedure

1. **Frame the problem**
   - List known data, unknowns and units. Convert everything to SI before calculating.
   - Write the assumptions: static or dynamic, linear or not, temperature, friction, constraints.
   - Name the reference standard when one exists: ISO 286 (tolerances), EN 13906 (springs), VDI 2230 (bolted joints), ISO 3601 (O-rings), EN 1993 or classic texts (Niemann, Shigley) for strength.

2. **Choose the model**
   - Write the formula and its source.
   - For elastomers, warn when you use a linear model: modulus, hysteresis and compression set depend on temperature, strain rate and ageing. Propose Mooney-Rivlin or neo-Hookean when strains exceed 10-15%.

3. **Primary calculation in Python**
   - Run the calculation in Python. Use the `pint` library for units (install it if missing).
   - Print intermediate steps with units.

4. **Independent check**
   - Repeat the calculation with Wolfram (Wolfram Language for formulas and ODEs, Wolfram|Alpha for conversions and properties) when the connector is available.
   - Without Wolfram, use an alternative method: closed form against numerical integration, or an order-of-magnitude estimate.
   - If the two paths differ by more than 1%, stop, find the cause and state it.

5. **Margins and sensitivity**
   - Compute the safety factor against the relevant limit (yield, fatigue, crushing pressure, maximum compound temperature).
   - Vary the two most uncertain parameters by ±10% and report the effect on the result.

6. **Material properties**
   - Never invent values. If they are missing, ask the user or give a range with its source (supplier datasheet, MatWeb, standard).

## Output format

- Input data table with units and source.
- Numbered assumptions.
- Result with units and significant figures consistent with the data.
- Outcome of the independent check (% deviation).
- Safety factor and sensitivity.
- One-line verdict: verified, verified with reservations, not verified.
- Weak points: the assumptions that, if false, change the verdict.

Active voice, direct sentences, in the user's language. No preamble.

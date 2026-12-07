# Calculation chain and FEM

## Four levels

1. **Order of magnitude**: hand calculation in three lines. Sets the scale of the result.
2. **Closed form**: with verified-engineering-calc (Python + Wolfram, units, numbered assumptions).
3. **FEM**: only where the formula does not hold.
4. **Test bench**: test plan that measures the critical number.

Each level confirms the previous one within a declared threshold (typical: 15% between levels 1 and 2, 10% between 2 and 3). If it diverges, look for the wrong assumption before proceeding.

Example of a hidden assumption: steel cantilever 100 × 10 mm, 2D FEM 1.74 mm, beam formula 1.90 mm. The FEM model worked in plane strain, the formula in plane stress. With the same assumption the formula gives 1.73 mm.

## When FEM is needed

- large strains (rubbers compressed beyond 10%)
- non-linear material (hyperelastic, plastic)
- irregular geometry, fillets, notches where tabulated stress-concentration factors do not cover the case
- parametric comparison of many variants
- natural modes of non-standard shapes

If the closed form covers the case with expected error below 10%, FEM is not needed.

## Sandbox tool: `scripts/fem_axisymmetric.py`

Install: `pip install --break-system-packages scikit-fem scipy`
Self-test: `python scripts/fem_axisymmetric.py --collaudo` (about 30 s)

What it does:
- axisymmetric (r, z) sections generated in code: rollers, sleeves, filling seals, gaskets, bushings
- linear elastic
- compressible neo-Hookean at large strain, Newton with load steps and consistent predictor
- prescribed displacement constraints, face pressures, reaction forces for the full ring

Self-tests passed:
| Case | FEM | Exact | Deviation |
|---|---|---|---|
| Lamé, thick cylinder a=10 b=20 mm, p=10 MPa, inner u_r | 0.9079 µm | 0.9079 µm | 0.003% |
| Lamé, outer u_r | 0.5778 µm | 0.5778 µm | 0.000% |
| Neo-Hookean, disc R=H=10 mm, E=5 MPa, ν=0.45, 30% compression, force | 681.63 N | 681.63 N | < 0.01% |
| Neo-Hookean, free-edge u_r | 1.7085 mm | 1.7085 mm | < 0.01% |

Convergence example: bonded disc R=10 H=5 mm, E=5 MPa, 20% compression.
| Degrees of freedom | Force ν=0.45 | Force ν=0.49 |
|---|---|---|
| 90 | 843.1 N | 1349.0 N |
| 306 | 795.4 N | 1196.5 N |
| 1122 | 776.3 N | 1151.1 N |

Two lessons from these numbers:
- Bonded edges concentrate strain: the force drops 2.4% between the last two levels. Refine until the change between two levels stays below 2%.
- Going from ν=0.45 to ν=0.49 raises stiffness by 48%. On confined rubbers compressibility decides the result: derive it from data, do not guess it.

Limits:
- P2 displacement-only elements: reliable up to ν=0.49. Real rubbers (K/G ratio near 1000) need mixed u-p formulations, to be added when a project requires them.
- no frictional contact; no STEP import (the mesher and its libraries are missing).
- non-axisymmetric sections: use a commercial FEM package (e.g. SolidWorks Simulation).

Typical use: define geometry and constraints with `mesh_rettangolo` and a function `vincoli(basis, u, s)`, call `newton_neohooke`, read the reaction with `forza_reazione_neohooke`. The full pattern is in `esempio_incollato`.

## Parametric studies

The sandbox advantage: 10-20 variants of thickness, hardness, fillet radius in one run. Output table: variant, force, maximum strain, convergence deviation. Remember the consumption rule: above 10 variants the phase costs 2 extra units.

## Rubbers: material data

FEM on a rubber is only as good as the compound data.
- Recommended tests: uniaxial tension, pure (planar) shear, equibiaxial. From these, fit neo-Hookean, Mooney-Rivlin or Yeoh.
- Shore A hardness alone: estimate E with Gent's correlation, uncertainty ±30%. State the uncertainty in the result.
- Durability: compression set, stress relaxation, ageing at temperature and in the process fluid.

## Commercial FEM setup

Claude prepares the setup to reproduce in the user's FEM package:
1. allowed simplifications (fillets removed far from the critical zone, symmetries)
2. material with data source
3. constraints and loads with physical justification
4. contacts: type, friction, tolerance
5. mesh: global size, local refinement, quality check
6. convergence study on at least three levels

## Checking the user's FEM results

Before accepting a FEM result check:
- constraint reactions equal to applied loads (deviation below 1%)
- convergence of the critical quantity between two mesh levels
- peaks at sharp corners: geometric singularities, not real stresses
- units and order of magnitude against level 1
- deformed shape consistent with physical intuition

## Statistics

- Monte Carlo on tolerance chains: distribution of clearance or interference, percentage out of specification.
- DOE for the bench: fractional factorial when factors exceed four.
- Weibull for life: shape parameter and B10 life from cycles to failure.

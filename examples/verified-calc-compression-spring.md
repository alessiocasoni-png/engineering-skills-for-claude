# Example: verified-engineering-calc on a compression spring

Prompt: *"Check a helical compression spring: wire 2 mm, mean diameter 16 mm, 8 active coils, spring steel EN 10270-1 SH, static load 60 N."*

The values below come from a real run of the skill (Python with `pint`, cross-checked in Wolfram Language).

## Input data

| Quantity | Value | Source |
|---|---|---|
| Wire diameter d | 2 mm | given |
| Mean coil diameter D | 16 mm | given |
| Active coils n | 8 | given |
| Shear modulus G | 81 500 MPa | EN 13906-1, spring steel |
| Tensile strength Rm | 1 920 MPa | EN 10270-1 SH, d = 2 mm, minimum |
| Load F | 60 N | given |

## Assumptions

1. Static load, room temperature.
2. Wahl factor for stress correction.
3. Allowable shear stress 0.5·Rm (static, EN 13906-1 approach).

## Results

| Quantity | Python | Wolfram | Deviation |
|---|---|---|---|
| Spring rate k | 4.974 N/mm | 4.974 N/mm | < 0.01% |
| Corrected shear stress τ | 361.8 MPa | 361.8 MPa | < 0.01% |

- Deflection at 60 N: 12.06 mm
- Spring index w = 8, Wahl factor 1.184
- Safety factor against 960 MPa: **2.65**

## Sensitivity (±10%)

| Variation | τ | Safety factor |
|---|---|---|
| d −10% | 488 MPa | 1.97 |
| d +10% | 276 MPa | 3.47 |
| F +10% | 398 MPa | 2.41 |

## Verdict

Verified for static load. Weak point: the check does not cover fatigue. Under cyclic load, rerun with the Goodman diagram of EN 13906-1 and the stress range.

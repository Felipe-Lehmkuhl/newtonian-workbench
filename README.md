# Newtonian Workbench

**Practical optical and balance calculations for a hand-pointed Newtonian telescope.**

A small dependency-free Python library and CLI for eyepiece selection,
aperture-mask tradeoffs, secondary-mirror sizing, ideal field drift and axial
balance. It turns common design checks into explicit, repeatable numbers.

![Calculated aperture tradeoffs for a 114/900 telescope](docs/aperture-study.png)

## Origin

Felipe built a 114 mm aperture, 900 mm nominal focal-length Newtonian telescope
with a PVC tube, wooden two-axis mount, sliding balance clamp, custom printed
mirror supports and an unpowered alignment sight. Observations included the
Moon, Jupiter, Saturn and Orion Nebula. The telescope is manually pointed;
it has **no motorized tracking system**.

An aperture mask reduced a repeated-image problem at the cost of brightness.
The actual optical fault remains undiagnosed. The software introduced here is
a new AI-assisted analysis toolkit, not a claim to have measured the mirror
figure or reconstructed an old program.



<img src="docs/photos/telescope.png" alt="The manually pointed PVC-tube Newtonian telescope and wooden mount." width="360">

*The manually pointed PVC-tube Newtonian telescope and wooden mount.* [More original photos](docs/photos/).

## Quick start

Python 3.10+; no runtime dependencies.

```bash
python -m pip install .
python -m unittest discover -s tests -v
newtonian eyepiece 10 --afov 50
newtonian --obstruction 25 mask 114 100 90 80 70
newtonian secondary 180 --field 10
newtonian balance 1000:0 200:300
python -m examples.aperture_study
```

The same commands work as `python newtonian.py ...`. The default 114/900
configuration uses the documented nominal optics. Secondary obstruction is
zero unless provided; measure it yourself for meaningful light-area estimates.
The example 25 mm obstruction, 180 mm intercept and mass positions are
illustrative, not measurements of the physical scope.

```python
from newtonian import Newtonian, drift_seconds, balance_position
scope = Newtonian(114, 900, 25)  # example secondary diameter
view = scope.eyepiece(10, apparent_fov_deg=50)
print(view)                      # 90×, ~1.27 mm exit pupil, ~0.556° FOV
print(drift_seconds(view["true_fov_deg"], declination_deg=0))
print(balance_position([1000,200], [0,300]))  # 50 mm
```

| Calculation | Purpose |
|---|---|
| Focal ratio / magnification / exit pupil | Compare eyepieces |
| True field of view | Use apparent field approximation or known field-stop diameter |
| Aperture mask | Compare geometrical light area and ideal diffraction |
| Secondary sizing | Estimate projected minor axis for a desired illuminated field |
| Field drift | Estimate central crossing time on a stationary mount |
| Balance | Compute axial center of mass after accessory changes |

[Equations and limits](docs/optics.md) · [Build notes](docs/prototype.md)

## Limitations

These are first-order design calculations, not a full optical ray trace. They
do not predict mirror aberrations, atmospheric seeing, tube reflection, field
curvature, collimation errors or actual image quality. The mask model assumes
a concentric circular aperture and obstruction, not the exact cardboard mask.
The Rayleigh number assumes an ideal unobstructed circular pupil. There is
no motor, camera, ephemeris or physical mount control in the library.

Never aim an unfiltered telescope at the Sun. Calculations and ordinary
aperture masks are **not** solar filters.

Code and new documentation: MIT; project photographs: CC BY 4.0. See [CONTRIBUTING.md](CONTRIBUTING.md).

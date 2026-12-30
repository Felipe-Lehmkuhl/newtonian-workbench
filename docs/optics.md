# Equations, interpretation and validation

Units: mm for physical dimensions, nm for wavelength, degrees for fields of
view and declination; Rayleigh angle in arcseconds.

- Focal ratio = F/D.
- Magnification M = F/f_e, and exit pupil = D/M.
- Approximate true field = apparent field/M. With a measured field stop d,
  use 2 atan(d/(2F)) converted to degrees.
- Clear geometric area = π(D²-d_obs²)/4 for a centered circular obstruction.
  Relative area is not the measured brightness: reflectivity, seeing and
  eyepiece transmission matter.
- Ideal Rayleigh separation = 1.22 λ/D radians, converted to arcseconds.
  This is for an unobstructed circular aperture; it is not a contrast metric
  for the obstructed Newtonian pupil.
- Paraxial minimum projected secondary minor axis = D*s/F + I*(1-s/F),
  where s is distance from the secondary to focal plane along the folded
  optical path and I is the desired fully illuminated focal-plane diameter.
  The first term is the on-axis converging cone; the second allows off-axis
  displacement of the bundle at the intercept. Does not include offset,
  mounting clips or tolerances.
- Small-field center-crossing drift estimate = field_deg × 86164.0905 /
  (360 cos δ), using a sidereal day of 86164.0905 s. Valid only for a
  centrally crossing object and small fields; not a camera exposure limit.
- Center of mass along a tube axis = Σ m_i*x_i / Σ m_i. Accessory positions
  should share one datum and the balance solution does not include off-axis
  torques or bearing friction.

The CLI evaluates these equations directly. Tests compare analytic special
cases, obstruction retention ratios, field-stop geometry, equatorial and
60° drift, and weighted balance. No empirical optical measurements were
collected for this release. The prototype's repeated image was improved by
masking, but this does not identify a cause.

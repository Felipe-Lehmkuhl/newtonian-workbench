from newtonian import Newtonian
scope=Newtonian(114,900,25) # 25 mm example secondary; measure your own.
print("Aperture   f/     clear area retained   ideal Rayleigh")
for d in (114,100,90,80,70):
    m=scope.masked(d)
    print(f"{d:3} mm     {m.focal_ratio:4.1f}   {m.clear_area_mm2/scope.clear_area_mm2:7.1%}              {m.rayleigh_arcsec():.2f} arcsec")

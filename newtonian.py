"""First-order optical and mechanical calculations for manual Newtonian telescopes.

Lengths in millimetres; angles in degrees, except diffraction in arcseconds.
No telescope control or ephemeris claims.
"""
from dataclasses import dataclass
from math import atan, degrees, isfinite, pi
from typing import Sequence
import argparse
import json


def positive(x: float, name: str) -> float:
    x=float(x)
    if not isfinite(x) or x<=0:
        raise ValueError(f"{name} must be finite and positive")
    return x


@dataclass(frozen=True)
class Newtonian:
    aperture_mm: float = 114
    focal_length_mm: float = 900
    obstruction_mm: float = 0

    def __post_init__(self):
        positive(self.aperture_mm,"aperture"); positive(self.focal_length_mm,"focal length")
        if not isfinite(self.obstruction_mm) or not 0<=self.obstruction_mm<self.aperture_mm:
            raise ValueError("Secondary obstruction must be nonnegative and smaller than aperture")

    @property
    def focal_ratio(self): return self.focal_length_mm/self.aperture_mm

    @property
    def clear_area_mm2(self): return pi/4*(self.aperture_mm**2-self.obstruction_mm**2)

    def rayleigh_arcsec(self,wavelength_nm=550):
        """Unobstructed circular-aperture Rayleigh estimate; not image quality prediction."""
        return 1.22*positive(wavelength_nm,"wavelength")*1e-6/self.aperture_mm*180/pi*3600

    def masked(self, diameter_mm):
        positive(diameter_mm,"mask diameter")
        if diameter_mm>self.aperture_mm: raise ValueError("Mask cannot enlarge primary")
        return Newtonian(diameter_mm,self.focal_length_mm,self.obstruction_mm)

    def eyepiece(self, focal_mm, apparent_fov_deg=50, field_stop_mm=None):
        f=positive(focal_mm,"eyepiece focal length")
        apparent=positive(apparent_fov_deg,"apparent field")
        if apparent>=180: raise ValueError("apparent field must be <180 degrees")
        magnification=self.focal_length_mm/f
        exit_pupil=self.aperture_mm/magnification
        if field_stop_mm is None:
            true_fov=apparent/magnification
            method="approx_apparent_over_magnification"
        else:
            true_fov=degrees(2*atan(positive(field_stop_mm,"field stop")/(2*self.focal_length_mm)))
            method="geometric_field_stop"
        return {"magnification":magnification,"exit_pupil_mm":exit_pupil,
                "true_fov_deg":true_fov,"method":method}

    def secondary_minor_axis(self, intercept_mm, fully_illuminated_field_mm=0):
        """Paraxial ideal minimum projected minor axis for a desired focal-plane field diameter.

        intercept = secondary center to focal plane along folded optical axis.
        Does not include offset, tube clearances, holder obstruction or tolerances.
        """
        s=positive(intercept_mm,"intercept")
        if s>=self.focal_length_mm: raise ValueError("intercept must be smaller than focal length")
        f=float(fully_illuminated_field_mm)
        if not isfinite(f) or f<0: raise ValueError("field diameter must be finite and nonnegative")
        return self.aperture_mm*s/self.focal_length_mm+f*(1-s/self.focal_length_mm)


def drift_seconds(true_fov_deg, declination_deg=0):
    """Approximate central field-crossing time for a fixed mount (small field).
    Sidereal angular rate 360/86164.0905 deg/s, multiplied by cos(declination).
    """
    from math import radians, cos
    f=positive(true_fov_deg,"field")
    if f>5: raise ValueError("small-field approximation restricted to <=5 degrees")
    if not isfinite(declination_deg) or abs(declination_deg)>=90:
        raise ValueError("declination must be strictly between -90 and 90")
    return f*86164.0905/(360*cos(radians(declination_deg)))


def balance_position(masses_g: Sequence[float], positions_mm: Sequence[float]):
    """Axial center of mass for a sliding tube clamp; ignores off-axis torque."""
    if len(masses_g)!=len(positions_mm) or not masses_g: raise ValueError("matching nonempty masses and positions required")
    m=[positive(v,"mass") for v in masses_g]
    x=[float(v) for v in positions_mm]
    if not all(isfinite(v) for v in x): raise ValueError("positions must be finite")
    return sum(a*b for a,b in zip(m,x))/sum(m)


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--aperture",type=float,default=114);p.add_argument("--focal-length",type=float,default=900);p.add_argument("--obstruction",type=float,default=0)
    sub=p.add_subparsers(dest="command",required=True)
    a=sub.add_parser("eyepiece");a.add_argument("focal_mm",type=float);a.add_argument("--afov",type=float,default=50);a.add_argument("--field-stop",type=float);a.add_argument("--declination",type=float,default=0)
    m=sub.add_parser("mask");m.add_argument("diameters",type=float,nargs="+")
    s=sub.add_parser("secondary");s.add_argument("intercept",type=float);s.add_argument("--field",type=float,default=0)
    b=sub.add_parser("balance");b.add_argument("components",nargs="+",help="mass_g:position_mm")
    args=p.parse_args(argv)
    try:
        n=Newtonian(args.aperture,args.focal_length,args.obstruction)
        if args.command=="eyepiece":
            result=n.eyepiece(args.focal_mm,args.afov,args.field_stop)
            result.update(focal_ratio=n.focal_ratio,rayleigh_arcsec=n.rayleigh_arcsec())
            if result["true_fov_deg"]<=5: result["drift_seconds_approx"]=drift_seconds(result["true_fov_deg"],args.declination)
        elif args.command=="mask":
            result=[]
            for d in args.diameters:
                t=n.masked(d)
                result.append({"aperture_mm":d,"focal_ratio":t.focal_ratio,"rayleigh_arcsec":t.rayleigh_arcsec(),"relative_clear_area":t.clear_area_mm2/n.clear_area_mm2})
        elif args.command=="secondary":
            result={"min_projected_minor_axis_mm":n.secondary_minor_axis(args.intercept,args.field)}
        else:
            pairs=[tuple(map(float,c.split(":"))) for c in args.components]
            if any(len(pair)!=2 for pair in pairs): raise ValueError("each component must be mass:position")
            masses,positions=zip(*pairs)
            result={"axial_center_of_mass_mm":balance_position(masses,positions)}
        print(json.dumps(result,indent=2))
    except ValueError as exc:
        p.error(str(exc))
    return 0

if __name__=="__main__": raise SystemExit(main())

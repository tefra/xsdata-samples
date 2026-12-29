from __future__ import annotations

from dataclasses import dataclass

from .ride_leg_ref_structure import RideLegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AlternativeModeLegRefStructure(RideLegRefStructure):
    """
    Type for Reference to a ALTERNATIVE MODE LEG.
    """

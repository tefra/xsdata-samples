from __future__ import annotations

from dataclasses import dataclass

from .pt_ride_leg_ref_structure import PtRideLegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TripLegRef(PtRideLegRefStructure):
    """
    Reference to a PT RIDE LEG.

    DEPRECATED Use PtRideLeg instead. v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

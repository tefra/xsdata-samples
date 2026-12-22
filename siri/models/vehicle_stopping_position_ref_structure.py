from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_place_space_ref_structure import (
    StopPlaceSpaceRefStructure,
)

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class VehicleStoppingPositionRefStructure(StopPlaceSpaceRefStructure):
    """
    Type for reference to VEHICLE STOPPING POSITION.
    """

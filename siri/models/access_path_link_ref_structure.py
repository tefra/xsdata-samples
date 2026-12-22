from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_place_component_ref_structure import (
    StopPlaceComponentRefStructure,
)

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class AccessPathLinkRefStructure(StopPlaceComponentRefStructure):
    """
    Type for reference to identifier of PATHLINK.
    """

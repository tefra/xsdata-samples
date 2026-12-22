from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_place_ref_structure import StopPlaceRefStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class StopPlaceRef(StopPlaceRefStructure):
    """
    Reference to a STOP PLACE.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/ifopt"

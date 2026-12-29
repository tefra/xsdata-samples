from __future__ import annotations

from dataclasses import dataclass, field

from .stop_place_version_structure import StopPlaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlace(StopPlaceVersionStructure):
    """
    Version of a named place where public transport may be accessed.

    May be a building complex (e.g. a station) or an on-street location.
    Can be a STOP PLACE, VEHICLE MEETING POINT, TAXI RANK. Note: If a
    master id exists for a StopPlace (must be stable and globally unique),
    then it is best used in the id. Optimally it would be built according
    IFOPT. It can also be put into one of the privateCodes in addition. If
    it is stored in KeyValue, then it should be documented well, so that
    importing systems know, which id is the relevant one.

    Attributes:
        id: Identifier of STOP PLACE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )

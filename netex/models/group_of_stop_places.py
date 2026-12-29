from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_stop_places_structure import GroupOfStopPlacesStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfStopPlaces(GroupOfStopPlacesStructure):
    """
    Group of STOP PLACEs.

    Attributes:
        id: Identifier of GROUP of STOP PLACEs.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )

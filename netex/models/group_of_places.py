from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_places_version_structure import GroupOfPlacesVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfPlaces(GroupOfPlacesVersionStructure):
    """
    A grouping of PLACEs which will be commonly referenced for a specific
    purpose.

    Attributes:
        id: Identifier of GROUP OF PLACES.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )

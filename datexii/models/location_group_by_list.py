from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.location import Location
from datexii.models.location_group import LocationGroup

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LocationGroupByList(LocationGroup):
    location_contained_in_group: list[Location] = field(
        default_factory=list,
        metadata={
            "name": "locationContainedInGroup",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "min_occurs": 2,
        },
    )
    location_group_by_list_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_locationGroupByListExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.location_group import LocationGroup
from datexii.models.multilingual_string import MultilingualString
from datexii.models.predefined_location import PredefinedLocation
from datexii.models.predefined_location_reference import (
    PredefinedLocationReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PredefinedLocationGroup(PredefinedLocationReference):
    predefined_location_group_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "predefinedLocationGroupName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    location_group: LocationGroup | None = field(
        default=None,
        metadata={
            "name": "locationGroup",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    predefined_location: list[PredefinedLocation] = field(
        default_factory=list,
        metadata={
            "name": "predefinedLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    predefined_location_group_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_predefinedLocationGroupExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )

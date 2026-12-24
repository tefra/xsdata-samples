from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.location import Location
from datexii.models.multilingual_string import MultilingualString
from datexii.models.predefined_location_reference import (
    PredefinedLocationReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PredefinedLocation(PredefinedLocationReference):
    predefined_location_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "predefinedLocationName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    location: Location = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    predefined_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_predefinedLocationExtension",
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

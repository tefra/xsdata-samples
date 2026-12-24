from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.location import Location
from datexii.models.predefined_location_versioned_reference import (
    PredefinedLocationVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LocationByReference(Location):
    predefined_location_reference: PredefinedLocationVersionedReference = (
        field(
            metadata={
                "name": "predefinedLocationReference",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            }
        )
    )
    location_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_locationByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

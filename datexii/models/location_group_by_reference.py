from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.location_group import LocationGroup
from datexii.models.predefined_location_group_versioned_reference_1 import (
    PredefinedLocationGroupVersionedReference1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LocationGroupByReference(LocationGroup):
    predefined_location_group_reference: PredefinedLocationGroupVersionedReference1 = field(
        metadata={
            "name": "predefinedLocationGroupReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    location_group_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_locationGroupByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

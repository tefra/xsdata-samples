from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.location_reference_extension_type import (
    LocationReferenceExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LocationReference:
    location_reference_extension: LocationReferenceExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_locationReferenceExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            },
        )
    )

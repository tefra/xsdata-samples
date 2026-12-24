from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class ExternalReferencing:
    external_location_code: str = field(
        metadata={
            "name": "externalLocationCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        }
    )
    external_referencing_system: str = field(
        metadata={
            "name": "externalReferencingSystem",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        }
    )
    external_referencing_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_externalReferencingExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.payload_publication import PayloadPublication
from datexii.models.predefined_location_reference import (
    PredefinedLocationReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PredefinedLocationsPublication(PayloadPublication):
    header_information: HeaderInformation = field(
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    predefined_location_reference: list[PredefinedLocationReference] = field(
        default_factory=list,
        metadata={
            "name": "predefinedLocationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "min_occurs": 1,
        },
    )
    predefined_locations_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_predefinedLocationsPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

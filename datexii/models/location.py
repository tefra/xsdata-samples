from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.external_referencing import ExternalReferencing
from datexii.models.location_extension_type import LocationExtensionType
from datexii.models.location_reference import LocationReference
from datexii.models.point_coordinates import PointCoordinates

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class Location(LocationReference):
    external_referencing: list[ExternalReferencing] = field(
        default_factory=list,
        metadata={
            "name": "externalReferencing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    coordinates_for_display: PointCoordinates | None = field(
        default=None,
        metadata={
            "name": "coordinatesForDisplay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    location_extension: LocationExtensionType | None = field(
        default=None,
        metadata={
            "name": "_locationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

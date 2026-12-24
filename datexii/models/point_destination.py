from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.destination import Destination
from datexii.models.extension_type import ExtensionType
from datexii.models.point_location import PointLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PointDestination(Destination):
    point_location: PointLocation = field(
        metadata={
            "name": "pointLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    point_destination_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pointDestinationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

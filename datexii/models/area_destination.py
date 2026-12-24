from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.area_location import AreaLocation
from datexii.models.destination import Destination
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AreaDestination(Destination):
    area_location: AreaLocation = field(
        metadata={
            "name": "areaLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    area_destination_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_areaDestinationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

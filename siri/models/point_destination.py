from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.destination_abstract import DestinationAbstract
from siri.models.extension_type import ExtensionType
from siri.models.point_1 import Point1

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class PointDestination(DestinationAbstract):
    point: Point1 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    point_destination_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "pointDestinationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )

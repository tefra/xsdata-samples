from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.mobility import Mobility
from datexii.models.traffic_element import TrafficElement

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Obstruction(TrafficElement):
    number_of_obstructions: int | None = field(
        default=None,
        metadata={
            "name": "numberOfObstructions",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    mobility_of_obstruction: Mobility | None = field(
        default=None,
        metadata={
            "name": "mobilityOfObstruction",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    obstruction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_obstructionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )

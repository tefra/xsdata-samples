from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_regulation import TrafficRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficRegulationsWithoutTrafficRegulationOrder:
    traffic_regulation: list[TrafficRegulation] = field(
        default_factory=list,
        metadata={
            "name": "trafficRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    traffic_regulations_without_traffic_regulation_order_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_trafficRegulationsWithoutTrafficRegulationOrderExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

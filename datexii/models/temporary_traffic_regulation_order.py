from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_regulation_order import TrafficRegulationOrder
from datexii.models.traffic_regulation_order_versioned_reference_1 import (
    TrafficRegulationOrderVersionedReference1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TemporaryTrafficRegulationOrder(TrafficRegulationOrder):
    overruled_traffic_regulation_order: list[
        TrafficRegulationOrderVersionedReference1
    ] = field(
        default_factory=list,
        metadata={
            "name": "overruledTrafficRegulationOrder",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    temporary_traffic_regulation_order_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_temporaryTrafficRegulationOrderExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

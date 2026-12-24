from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.dynamic_traffic_regulation import DynamicTrafficRegulation
from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_regulation import TrafficRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class DynamicTrafficManagement(DynamicTrafficRegulation):
    traffic_regulation: list[TrafficRegulation] = field(
        default_factory=list,
        metadata={
            "name": "trafficRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    dynamic_traffic_management_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dynamicTrafficManagementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

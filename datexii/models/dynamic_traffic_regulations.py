from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.dynamic_traffic_regulation import DynamicTrafficRegulation
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class DynamicTrafficRegulations:
    dynamic_traffic_regulation: list[DynamicTrafficRegulation] = field(
        default_factory=list,
        metadata={
            "name": "dynamicTrafficRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    dynamic_traffic_regulations_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dynamicTrafficRegulationsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

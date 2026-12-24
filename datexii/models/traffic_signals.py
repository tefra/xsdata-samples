from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.dynamic_traffic_regulation import DynamicTrafficRegulation
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficSignals(DynamicTrafficRegulation):
    traffic_signals_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficSignalsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

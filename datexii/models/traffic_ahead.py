from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_ahead_type_enum_2 import TrafficAheadTypeEnum2
from datexii.models.warning import Warning

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficAhead(Warning):
    traffic_ahead_type: TrafficAheadTypeEnum2 = field(
        metadata={
            "name": "trafficAheadType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    traffic_ahead_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficAheadExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_regulation import TrafficRegulation
from datexii.models.traffic_regulation_installer_type_enum_2 import (
    TrafficRegulationInstallerTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class AdHocTrafficRegulation:
    installer: TrafficRegulationInstallerTypeEnum2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    traffic_regulation: list[TrafficRegulation] = field(
        default_factory=list,
        metadata={
            "name": "trafficRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    ad_hoc_traffic_regulation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_adHocTrafficRegulationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

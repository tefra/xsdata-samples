from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class Strategy:
    version_time: XmlDateTime = field(
        metadata={
            "name": "versionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    strategy_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_strategyExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class DynamicTrafficRegulation:
    issuing_authority: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "issuingAuthority",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    dynamic_traffic_regulation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dynamicTrafficRegulationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

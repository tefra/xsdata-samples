from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.traffic_regulation import TrafficRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class ActivatedRegulation:
    actor: MultilingualString = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    issuing_authority: MultilingualString = field(
        metadata={
            "name": "issuingAuthority",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    regulation_id: str | None = field(
        default=None,
        metadata={
            "name": "regulationId",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "max_length": 1024,
        },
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
    activated_regulation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_activatedRegulationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

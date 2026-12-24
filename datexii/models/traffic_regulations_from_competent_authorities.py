from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_regulation_order import TrafficRegulationOrder

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficRegulationsFromCompetentAuthorities:
    traffic_regulation_order: list[TrafficRegulationOrder] = field(
        default_factory=list,
        metadata={
            "name": "trafficRegulationOrder",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    traffic_regulations_from_competent_authorities_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_trafficRegulationsFromCompetentAuthoritiesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

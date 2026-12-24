from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activated_regulation import ActivatedRegulation
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficRegulationsByAuthorisedActors:
    activated_regulation: list[ActivatedRegulation] = field(
        default_factory=list,
        metadata={
            "name": "activatedRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    traffic_regulations_by_authorised_actors_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_trafficRegulationsByAuthorisedActorsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

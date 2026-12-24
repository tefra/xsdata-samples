from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activation_status import ActivationStatus
from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_regulation_versioned_reference import (
    TrafficRegulationVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class TrafficRegulationActivation(ActivationStatus):
    traffic_regulation_reference: TrafficRegulationVersionedReference = field(
        metadata={
            "name": "trafficRegulationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    traffic_regulation_activation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficRegulationActivationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )

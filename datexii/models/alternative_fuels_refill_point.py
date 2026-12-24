from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.gas_connector_type_enum_2 import GasConnectorTypeEnum2
from datexii.models.hydrogen_fuelling_process_protocol_enum_4 import (
    HydrogenFuellingProcessProtocolEnum4,
)
from datexii.models.refill_point_2 import RefillPoint2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class AlternativeFuelsRefillPoint(RefillPoint2):
    connector: list[GasConnectorTypeEnum2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    other_connector: list[str] = field(
        default_factory=list,
        metadata={
            "name": "otherConnector",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            "max_length": 1024,
        },
    )
    hydrogen_process_protocol: HydrogenFuellingProcessProtocolEnum4 | None = (
        field(
            default=None,
            metadata={
                "name": "hydrogenProcessProtocol",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            },
        )
    )
    renewable_sources_ratio: float | None = field(
        default=None,
        metadata={
            "name": "renewableSourcesRatio",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    pressure: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    alternative_fuels_refill_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_alternativeFuelsRefillPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )

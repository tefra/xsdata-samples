from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.charging_mode_enum_3 import ChargingModeEnum3
from datexii.models.connector_format_type_enum_3 import (
    ConnectorFormatTypeEnum3,
)
from datexii.models.connector_type_enum_3 import ConnectorTypeEnum3
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class Connector1:
    class Meta:
        name = "Connector"

    connector_type: ConnectorTypeEnum3 = field(
        metadata={
            "name": "connectorType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        }
    )
    other_connector: str | None = field(
        default=None,
        metadata={
            "name": "otherConnector",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
            "max_length": 1024,
        },
    )
    country_of_domestic_socket: list[str] = field(
        default_factory=list,
        metadata={
            "name": "countryOfDomesticSocket",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
            "max_length": 2,
        },
    )
    charging_mode: ChargingModeEnum3 | None = field(
        default=None,
        metadata={
            "name": "chargingMode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    connector_format: ConnectorFormatTypeEnum3 | None = field(
        default=None,
        metadata={
            "name": "connectorFormat",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    max_power_at_socket: float = field(
        metadata={
            "name": "maxPowerAtSocket",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        }
    )
    voltage: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    maximum_current: float | None = field(
        default=None,
        metadata={
            "name": "maximumCurrent",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    connector_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_connectorExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )

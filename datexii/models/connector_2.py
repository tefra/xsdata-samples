from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.connector_format_type_enum_4 import (
    ConnectorFormatTypeEnum4,
)
from datexii.models.connector_type_enum_4 import ConnectorTypeEnum4
from datexii.models.extension_type import ExtensionType
from datexii.models.external_identifier import ExternalIdentifier

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class Connector2:
    class Meta:
        name = "Connector"

    connector_type: ConnectorTypeEnum4 = field(
        metadata={
            "name": "connectorType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    other_connector: str | None = field(
        default=None,
        metadata={
            "name": "otherConnector",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            "max_length": 1024,
        },
    )
    country_of_domestic_socket: list[str] = field(
        default_factory=list,
        metadata={
            "name": "countryOfDomesticSocket",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            "max_length": 2,
        },
    )
    connector_format: ConnectorFormatTypeEnum4 | None = field(
        default=None,
        metadata={
            "name": "connectorFormat",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    max_power_at_socket: float = field(
        metadata={
            "name": "maxPowerAtSocket",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    voltage: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    maximum_current: float | None = field(
        default=None,
        metadata={
            "name": "maximumCurrent",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    external_identifier: list[ExternalIdentifier] = field(
        default_factory=list,
        metadata={
            "name": "externalIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    connector_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_connectorExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.gas_connector_type_enum_1 import GasConnectorTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class GasConnectorTypeEnum2:
    class Meta:
        name = "_GasConnectorTypeEnum"

    value: GasConnectorTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

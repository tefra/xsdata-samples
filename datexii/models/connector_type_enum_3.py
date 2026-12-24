from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.connector_type_enum_1 import ConnectorTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ConnectorTypeEnum3:
    class Meta:
        name = "_ConnectorTypeEnum"

    value: ConnectorTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

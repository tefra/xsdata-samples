from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.connector_format_type_enum_2 import (
    ConnectorFormatTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class ConnectorFormatTypeEnum4:
    class Meta:
        name = "_ConnectorFormatTypeEnum"

    value: ConnectorFormatTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

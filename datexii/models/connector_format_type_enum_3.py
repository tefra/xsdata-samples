from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.connector_format_type_enum_1 import (
    ConnectorFormatTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ConnectorFormatTypeEnum3:
    class Meta:
        name = "_ConnectorFormatTypeEnum"

    value: ConnectorFormatTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

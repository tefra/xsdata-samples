from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.operator_action_origin_enum_1 import (
    OperatorActionOriginEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class OperatorActionOriginEnum2:
    class Meta:
        name = "_OperatorActionOriginEnum"

    value: OperatorActionOriginEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

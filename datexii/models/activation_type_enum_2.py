from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activation_type_enum_1 import ActivationTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class ActivationTypeEnum2:
    class Meta:
        name = "_ActivationTypeEnum"

    value: ActivationTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

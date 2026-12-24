from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.registrable_access_type_enum_1 import (
    RegistrableAccessTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class RegistrableAccessTypeEnum2:
    class Meta:
        name = "_RegistrableAccessTypeEnum"

    value: RegistrableAccessTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

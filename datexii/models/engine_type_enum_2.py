from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.engine_type_enum_1 import EngineTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class EngineTypeEnum2:
    class Meta:
        name = "_EngineTypeEnum"

    value: EngineTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.confidentiality_value_enum_1 import (
    ConfidentialityValueEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class ConfidentialityValueEnum2:
    class Meta:
        name = "_ConfidentialityValueEnum"

    value: ConfidentialityValueEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

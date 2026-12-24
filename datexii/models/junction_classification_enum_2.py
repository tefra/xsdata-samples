from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.junction_classification_enum_1 import (
    JunctionClassificationEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class JunctionClassificationEnum2:
    class Meta:
        name = "_JunctionClassificationEnum"

    value: JunctionClassificationEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

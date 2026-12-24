from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.computation_method_enum_1 import ComputationMethodEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class ComputationMethodEnum2:
    class Meta:
        name = "_ComputationMethodEnum"

    value: ComputationMethodEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

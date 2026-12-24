from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.measured_or_derived_data_type_enum_1 import (
    MeasuredOrDerivedDataTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class MeasuredOrDerivedDataTypeEnum2:
    class Meta:
        name = "_MeasuredOrDerivedDataTypeEnum"

    value: MeasuredOrDerivedDataTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

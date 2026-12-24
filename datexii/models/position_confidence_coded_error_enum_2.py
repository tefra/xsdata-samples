from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.position_confidence_coded_error_enum_1 import (
    PositionConfidenceCodedErrorEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PositionConfidenceCodedErrorEnum2:
    class Meta:
        name = "_PositionConfidenceCodedErrorEnum"

    value: PositionConfidenceCodedErrorEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

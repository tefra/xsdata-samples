from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.validity_status_enum_1 import ValidityStatusEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class ValidityStatusEnum2:
    class Meta:
        name = "_ValidityStatusEnum"

    value: ValidityStatusEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.operation_status_enum_1 import OperationStatusEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OperationStatusEnum3:
    class Meta:
        name = "_OperationStatusEnum"

    value: OperationStatusEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

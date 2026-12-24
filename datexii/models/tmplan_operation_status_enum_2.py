from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.tmplan_operation_status_enum_1 import (
    TmplanOperationStatusEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class TmplanOperationStatusEnum2:
    class Meta:
        name = "_TmplanOperationStatusEnum"

    value: TmplanOperationStatusEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

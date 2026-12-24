from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.information_status_enum_1 import InformationStatusEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class InformationStatusEnum2:
    class Meta:
        name = "_InformationStatusEnum"

    value: InformationStatusEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

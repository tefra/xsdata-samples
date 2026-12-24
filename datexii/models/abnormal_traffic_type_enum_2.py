from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.abnormal_traffic_type_enum_1 import (
    AbnormalTrafficTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class AbnormalTrafficTypeEnum2:
    class Meta:
        name = "_AbnormalTrafficTypeEnum"

    value: AbnormalTrafficTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

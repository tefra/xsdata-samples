from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.opening_status_enum_1 import OpeningStatusEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OpeningStatusEnum3:
    class Meta:
        name = "_OpeningStatusEnum"

    value: OpeningStatusEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

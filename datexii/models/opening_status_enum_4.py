from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.opening_status_enum_2 import OpeningStatusEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class OpeningStatusEnum4:
    class Meta:
        name = "_OpeningStatusEnum"

    value: OpeningStatusEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

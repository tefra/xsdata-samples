from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.unit_of_time_enum_1 import UnitOfTimeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class UnitOfTimeEnum2:
    class Meta:
        name = "_UnitOfTimeEnum"

    value: UnitOfTimeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

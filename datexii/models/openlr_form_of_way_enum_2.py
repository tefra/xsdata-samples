from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.openlr_form_of_way_enum_1 import OpenlrFormOfWayEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrFormOfWayEnum2:
    class Meta:
        name = "_OpenlrFormOfWayEnum"

    value: OpenlrFormOfWayEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

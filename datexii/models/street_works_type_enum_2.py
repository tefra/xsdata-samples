from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.street_works_type_enum_1 import StreetWorksTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


@dataclass(kw_only=True)
class StreetWorksTypeEnum2:
    class Meta:
        name = "_StreetWorksTypeEnum"

    value: StreetWorksTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

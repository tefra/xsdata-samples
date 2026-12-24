from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.gdd_service_category_enum_2 import GddServiceCategoryEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class GddServiceCategoryEnum4:
    class Meta:
        name = "_GddServiceCategoryEnum"

    value: GddServiceCategoryEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

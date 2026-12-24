from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.gdd_service_category_enum_1 import GddServiceCategoryEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class GddServiceCategoryEnum3:
    class Meta:
        name = "_GddServiceCategoryEnum"

    value: GddServiceCategoryEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

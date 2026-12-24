from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.accessibility_enum_1 import AccessibilityEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class AccessibilityEnum3:
    class Meta:
        name = "_AccessibilityEnum"

    value: AccessibilityEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

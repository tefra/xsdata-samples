from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.accessibility_enum_2 import AccessibilityEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class AccessibilityEnum4:
    class Meta:
        name = "_AccessibilityEnum"

    value: AccessibilityEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

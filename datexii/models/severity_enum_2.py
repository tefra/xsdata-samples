from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.severity_enum_1 import SeverityEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class SeverityEnum2:
    class Meta:
        name = "_SeverityEnum"

    value: SeverityEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

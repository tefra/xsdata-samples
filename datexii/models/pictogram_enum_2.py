from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.pictogram_enum_1 import PictogramEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class PictogramEnum2:
    class Meta:
        name = "_PictogramEnum"

    value: PictogramEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

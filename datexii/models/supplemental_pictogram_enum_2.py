from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.supplemental_pictogram_enum_1 import (
    SupplementalPictogramEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class SupplementalPictogramEnum2:
    class Meta:
        name = "_SupplementalPictogramEnum"

    value: SupplementalPictogramEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

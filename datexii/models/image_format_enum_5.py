from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.image_format_enum_2 import ImageFormatEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class ImageFormatEnum5:
    class Meta:
        name = "_ImageFormatEnum"

    value: ImageFormatEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

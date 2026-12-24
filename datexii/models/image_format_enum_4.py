from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.image_format_enum_1 import ImageFormatEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class ImageFormatEnum4:
    class Meta:
        name = "_ImageFormatEnum"

    value: ImageFormatEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

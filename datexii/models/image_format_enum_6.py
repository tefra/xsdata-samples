from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.image_format_enum_3 import ImageFormatEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class ImageFormatEnum6:
    class Meta:
        name = "_ImageFormatEnum"

    value: ImageFormatEnum3 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )

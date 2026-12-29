from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_rgb_color import CtRgbColor

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtIndexedColors:
    class Meta:
        name = "CT_IndexedColors"

    rgb_color: list[CtRgbColor] = field(
        default_factory=list,
        metadata={
            "name": "rgbColor",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )

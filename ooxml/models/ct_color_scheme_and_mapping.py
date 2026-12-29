from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_mapping import CtColorMapping
from ooxml.models.ct_color_scheme import CtColorScheme

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtColorSchemeAndMapping:
    class Meta:
        name = "CT_ColorSchemeAndMapping"

    clr_scheme: CtColorScheme = field(
        metadata={
            "name": "clrScheme",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    clr_map: CtColorMapping | None = field(
        default=None,
        metadata={
            "name": "clrMap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )

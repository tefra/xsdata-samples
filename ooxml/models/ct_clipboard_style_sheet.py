from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_base_styles import CtBaseStyles
from ooxml.models.ct_color_mapping import CtColorMapping

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtClipboardStyleSheet:
    class Meta:
        name = "CT_ClipboardStyleSheet"

    theme_elements: CtBaseStyles = field(
        metadata={
            "name": "themeElements",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    clr_map: CtColorMapping = field(
        metadata={
            "name": "clrMap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )

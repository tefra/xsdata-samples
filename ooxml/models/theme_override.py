from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_base_styles_override import CtBaseStylesOverride

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class ThemeOverride(CtBaseStylesOverride):
    class Meta:
        name = "themeOverride"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/main"

from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_empty_element import CtEmptyElement

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class ThemeManager(CtEmptyElement):
    class Meta:
        name = "themeManager"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/main"

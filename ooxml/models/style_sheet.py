from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_stylesheet import CtStylesheet

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class StyleSheet(CtStylesheet):
    class Meta:
        name = "styleSheet"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"

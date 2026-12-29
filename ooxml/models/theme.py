from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_office_style_sheet import CtOfficeStyleSheet

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class Theme(CtOfficeStyleSheet):
    class Meta:
        name = "theme"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/main"

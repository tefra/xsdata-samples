from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_graphical_object import CtGraphicalObject

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class Graphic(CtGraphicalObject):
    class Meta:
        name = "graphic"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/main"

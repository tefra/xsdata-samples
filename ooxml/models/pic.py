from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_picture_1 import CtPicture1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/picture"


@dataclass(kw_only=True)
class Pic(CtPicture1):
    class Meta:
        name = "pic"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/picture"

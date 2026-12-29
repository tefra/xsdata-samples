from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_blip import CtBlip

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class Blip(CtBlip):
    class Meta:
        name = "blip"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/main"

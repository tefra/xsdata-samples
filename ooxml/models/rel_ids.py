from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_rel_ids import CtRelIds

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class RelIds(CtRelIds):
    class Meta:
        name = "relIds"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"

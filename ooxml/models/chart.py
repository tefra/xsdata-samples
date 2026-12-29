from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_rel_id import CtRelId

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class Chart(CtRelId):
    class Meta:
        name = "chart"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/chart"

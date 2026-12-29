from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_stroke_child import CtStrokeChild

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Bottom(CtStrokeChild):
    class Meta:
        name = "bottom"
        namespace = "urn:schemas-microsoft-com:office:office"

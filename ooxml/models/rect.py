from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_rect import CtRect

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Rect(CtRect):
    class Meta:
        name = "rect"
        namespace = "urn:schemas-microsoft-com:vml"

from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_stroke import CtStroke

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Stroke(CtStroke):
    class Meta:
        name = "stroke"
        namespace = "urn:schemas-microsoft-com:vml"

from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_poly_line import CtPolyLine

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Polyline(CtPolyLine):
    class Meta:
        name = "polyline"
        namespace = "urn:schemas-microsoft-com:vml"

from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_line import CtLine

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Line(CtLine):
    class Meta:
        name = "line"
        namespace = "urn:schemas-microsoft-com:vml"

from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_arc import CtArc

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Arc(CtArc):
    class Meta:
        name = "arc"
        namespace = "urn:schemas-microsoft-com:vml"

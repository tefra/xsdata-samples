from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_fill_3 import CtFill3

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Fill2(CtFill3):
    class Meta:
        name = "fill"
        namespace = "urn:schemas-microsoft-com:vml"

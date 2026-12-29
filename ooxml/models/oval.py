from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_oval import CtOval

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Oval(CtOval):
    class Meta:
        name = "oval"
        namespace = "urn:schemas-microsoft-com:vml"

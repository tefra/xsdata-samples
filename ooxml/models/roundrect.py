from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_round_rect import CtRoundRect

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Roundrect(CtRoundRect):
    class Meta:
        name = "roundrect"
        namespace = "urn:schemas-microsoft-com:vml"

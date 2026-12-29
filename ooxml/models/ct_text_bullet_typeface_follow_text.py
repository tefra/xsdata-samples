from __future__ import annotations

from dataclasses import dataclass

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextBulletTypefaceFollowText:
    class Meta:
        name = "CT_TextBulletTypefaceFollowText"

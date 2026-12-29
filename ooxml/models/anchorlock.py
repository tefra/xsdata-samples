from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_anchor_lock import CtAnchorLock

__NAMESPACE__ = "urn:schemas-microsoft-com:office:word"


@dataclass(kw_only=True)
class Anchorlock(CtAnchorLock):
    class Meta:
        name = "anchorlock"
        namespace = "urn:schemas-microsoft-com:office:word"

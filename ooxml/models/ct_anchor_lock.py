from __future__ import annotations

from dataclasses import dataclass

__NAMESPACE__ = "urn:schemas-microsoft-com:office:word"


@dataclass(kw_only=True)
class CtAnchorLock:
    class Meta:
        name = "CT_AnchorLock"

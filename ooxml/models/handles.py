from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_handles import CtHandles

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Handles(CtHandles):
    class Meta:
        name = "handles"
        namespace = "urn:schemas-microsoft-com:vml"

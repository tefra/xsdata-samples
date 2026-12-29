from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_background_3 import CtBackground3

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Background(CtBackground3):
    class Meta:
        name = "background"
        namespace = "urn:schemas-microsoft-com:vml"

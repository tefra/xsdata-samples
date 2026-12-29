from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_fill_2 import CtFill2

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Fill1(CtFill2):
    class Meta:
        name = "fill"
        namespace = "urn:schemas-microsoft-com:office:office"

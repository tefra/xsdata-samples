from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_ink import CtInk

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Ink(CtInk):
    class Meta:
        name = "ink"
        namespace = "urn:schemas-microsoft-com:office:office"

from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_skew import CtSkew

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Skew(CtSkew):
    class Meta:
        name = "skew"
        namespace = "urn:schemas-microsoft-com:office:office"

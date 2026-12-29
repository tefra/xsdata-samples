from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_border_3 import CtBorder3

__NAMESPACE__ = "urn:schemas-microsoft-com:office:word"


@dataclass(kw_only=True)
class Bordertop(CtBorder3):
    class Meta:
        name = "bordertop"
        namespace = "urn:schemas-microsoft-com:office:word"

from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_empty_4 import CtEmpty4

__NAMESPACE__ = "urn:schemas-microsoft-com:office:powerpoint"


@dataclass(kw_only=True)
class Iscomment(CtEmpty4):
    class Meta:
        name = "iscomment"
        namespace = "urn:schemas-microsoft-com:office:powerpoint"

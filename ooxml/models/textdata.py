from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_rel_4 import CtRel4

__NAMESPACE__ = "urn:schemas-microsoft-com:office:powerpoint"


@dataclass(kw_only=True)
class Textdata(CtRel4):
    class Meta:
        name = "textdata"
        namespace = "urn:schemas-microsoft-com:office:powerpoint"

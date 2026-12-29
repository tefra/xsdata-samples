from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_numbering import CtNumbering

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class Numbering(CtNumbering):
    class Meta:
        name = "numbering"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

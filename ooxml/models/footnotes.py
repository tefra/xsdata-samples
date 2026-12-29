from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_footnotes import CtFootnotes

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class Footnotes(CtFootnotes):
    class Meta:
        name = "footnotes"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

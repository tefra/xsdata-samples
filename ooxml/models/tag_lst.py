from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_tag_list import CtTagList

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class TagLst(CtTagList):
    class Meta:
        name = "tagLst"
        namespace = (
            "http://schemas.openxmlformats.org/presentationml/2006/main"
        )

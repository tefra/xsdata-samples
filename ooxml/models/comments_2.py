from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_comments_2 import CtComments2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Comments2(CtComments2):
    class Meta:
        name = "comments"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"

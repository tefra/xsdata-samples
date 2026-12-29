from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_comments_1 import CtComments1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class Comments1(CtComments1):
    class Meta:
        name = "comments"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

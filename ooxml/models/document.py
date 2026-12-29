from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_document import CtDocument

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class Document(CtDocument):
    class Meta:
        name = "document"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )

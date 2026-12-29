from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_string_tag import CtStringTag

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTagList:
    class Meta:
        name = "CT_TagList"

    tag: list[CtStringTag] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )

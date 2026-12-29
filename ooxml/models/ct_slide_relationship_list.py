from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_slide_relationship_list_entry import (
    CtSlideRelationshipListEntry,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideRelationshipList:
    class Meta:
        name = "CT_SlideRelationshipList"

    sld: list[CtSlideRelationshipListEntry] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )

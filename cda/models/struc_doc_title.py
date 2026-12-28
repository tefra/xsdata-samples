from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.struc_doc_footnote_ref import StrucDocFootnoteRef
from cda.models.struc_doc_sub import StrucDocSub
from cda.models.struc_doc_sup import StrucDocSup
from cda.models.struc_doc_title_content import (
    StrucDocTitleContent,
    StrucDocTitleFootnote,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class StrucDocTitle:
    class Meta:
        name = "StrucDoc.Title"

    id: str | None = field(
        default=None,
        metadata={
            "name": "ID",
            "type": "Attribute",
            "id": True,
        },
    )
    language: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    style_code: list[str] = field(
        default_factory=list,
        metadata={
            "name": "styleCode",
            "type": "Attribute",
            "tokens": True,
        },
    )
    media_type: str = field(
        init=False,
        default="text/x-hl7-title+xml",
        metadata={
            "name": "mediaType",
            "type": "Attribute",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "content",
                    "type": StrucDocTitleContent,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "sub",
                    "type": StrucDocSub,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "sup",
                    "type": StrucDocSup,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "br",
                    "type": str,
                    "namespace": "urn:hl7-org:v3",
                    "max_length": 0,
                },
                {
                    "name": "footnote",
                    "type": StrucDocTitleFootnote,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "footnoteRef",
                    "type": StrucDocFootnoteRef,
                    "namespace": "urn:hl7-org:v3",
                },
            ),
        },
    )

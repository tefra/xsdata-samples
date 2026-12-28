from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from cda.models.struc_doc_col import StrucDocCol
from cda.models.struc_doc_colgroup import StrucDocColgroup
from cda.models.struc_doc_content_revised import StrucDocContentRevised
from cda.models.struc_doc_footnote_ref import StrucDocFootnoteRef
from cda.models.struc_doc_list_list_type import StrucDocListListType
from cda.models.struc_doc_sub import StrucDocSub
from cda.models.struc_doc_sup import StrucDocSup
from cda.models.struc_doc_table_frame import StrucDocTableFrame
from cda.models.struc_doc_table_rules import StrucDocTableRules
from cda.models.struc_doc_tbody_align import StrucDocTbodyAlign
from cda.models.struc_doc_tbody_valign import StrucDocTbodyValign
from cda.models.struc_doc_td_align import StrucDocTdAlign
from cda.models.struc_doc_td_scope import StrucDocTdScope
from cda.models.struc_doc_td_valign import StrucDocTdValign
from cda.models.struc_doc_tfoot_align import StrucDocTfootAlign
from cda.models.struc_doc_tfoot_valign import StrucDocTfootValign
from cda.models.struc_doc_th_align import StrucDocThAlign
from cda.models.struc_doc_th_scope import StrucDocThScope
from cda.models.struc_doc_th_valign import StrucDocThValign
from cda.models.struc_doc_thead_align import StrucDocTheadAlign
from cda.models.struc_doc_thead_valign import StrucDocTheadValign
from cda.models.struc_doc_tr_align import StrucDocTrAlign
from cda.models.struc_doc_tr_valign import StrucDocTrValign

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class StrucDocCaption:
    class Meta:
        name = "StrucDoc.Caption"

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
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "linkHtml",
                    "type": ForwardRef("StrucDocLinkHtml"),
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
                    "name": "footnote",
                    "type": ForwardRef("StrucDocFootnote"),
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


@dataclass(kw_only=True)
class StrucDocRenderMultiMedia:
    class Meta:
        name = "StrucDoc.RenderMultiMedia"

    caption: StrucDocCaption | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    referenced_object: list[str] = field(
        default_factory=list,
        metadata={
            "name": "referencedObject",
            "type": "Attribute",
            "tokens": True,
            "idref": True,
            "required": True,
        },
    )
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


@dataclass(kw_only=True)
class StrucDocContent:
    class Meta:
        name = "StrucDoc.Content"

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
    revised: StrucDocContentRevised | None = field(
        default=None,
        metadata={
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
                    "type": ForwardRef("StrucDocContent"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "linkHtml",
                    "type": ForwardRef("StrucDocLinkHtml"),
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
                    "type": ForwardRef("StrucDocFootnote"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "footnoteRef",
                    "type": StrucDocFootnoteRef,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "renderMultiMedia",
                    "type": StrucDocRenderMultiMedia,
                    "namespace": "urn:hl7-org:v3",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class StrucDocFootnote:
    class Meta:
        name = "StrucDoc.Footnote"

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
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "content",
                    "type": StrucDocContent,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "linkHtml",
                    "type": ForwardRef("StrucDocLinkHtml"),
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
                    "name": "renderMultiMedia",
                    "type": StrucDocRenderMultiMedia,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "paragraph",
                    "type": ForwardRef("StrucDocParagraph"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "list",
                    "type": ForwardRef("StrucDocList"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "table",
                    "type": ForwardRef("StrucDocTable"),
                    "namespace": "urn:hl7-org:v3",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class StrucDocLinkHtml:
    class Meta:
        name = "StrucDoc.LinkHtml"

    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rel: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rev: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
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
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "footnote",
                    "type": StrucDocFootnote,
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


@dataclass(kw_only=True)
class StrucDocParagraph:
    class Meta:
        name = "StrucDoc.Paragraph"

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
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "caption",
                    "type": StrucDocCaption,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "content",
                    "type": StrucDocContent,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "linkHtml",
                    "type": StrucDocLinkHtml,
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
                    "type": StrucDocFootnote,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "footnoteRef",
                    "type": StrucDocFootnoteRef,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "renderMultiMedia",
                    "type": StrucDocRenderMultiMedia,
                    "namespace": "urn:hl7-org:v3",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class StrucDocTh:
    class Meta:
        name = "StrucDoc.Th"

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
    abbr: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    axis: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    headers: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
            "idref": True,
        },
    )
    scope: StrucDocThScope | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rowspan: str = field(
        default="1",
        metadata={
            "type": "Attribute",
        },
    )
    colspan: str = field(
        default="1",
        metadata={
            "type": "Attribute",
        },
    )
    align: StrucDocThAlign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    char: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    charoff: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: StrucDocThValign | None = field(
        default=None,
        metadata={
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
                    "type": StrucDocContent,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "linkHtml",
                    "type": StrucDocLinkHtml,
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
                    "type": StrucDocFootnote,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "footnoteRef",
                    "type": StrucDocFootnoteRef,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "renderMultiMedia",
                    "type": StrucDocRenderMultiMedia,
                    "namespace": "urn:hl7-org:v3",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class StrucDocItem:
    class Meta:
        name = "StrucDoc.Item"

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
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "caption",
                    "type": StrucDocCaption,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "content",
                    "type": StrucDocContent,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "linkHtml",
                    "type": StrucDocLinkHtml,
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
                    "type": StrucDocFootnote,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "footnoteRef",
                    "type": StrucDocFootnoteRef,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "renderMultiMedia",
                    "type": StrucDocRenderMultiMedia,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "paragraph",
                    "type": StrucDocParagraph,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "list",
                    "type": ForwardRef("StrucDocList"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "table",
                    "type": ForwardRef("StrucDocTable"),
                    "namespace": "urn:hl7-org:v3",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class StrucDocList:
    class Meta:
        name = "StrucDoc.List"

    caption: StrucDocCaption | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    item: list[StrucDocItem] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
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
    list_type: StrucDocListListType = field(
        default=StrucDocListListType.UNORDERED,
        metadata={
            "name": "listType",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class StrucDocTd:
    class Meta:
        name = "StrucDoc.Td"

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
    abbr: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    axis: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    headers: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
            "idref": True,
        },
    )
    scope: StrucDocTdScope | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rowspan: str = field(
        default="1",
        metadata={
            "type": "Attribute",
        },
    )
    colspan: str = field(
        default="1",
        metadata={
            "type": "Attribute",
        },
    )
    align: StrucDocTdAlign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    char: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    charoff: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: StrucDocTdValign | None = field(
        default=None,
        metadata={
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
                    "type": StrucDocContent,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "linkHtml",
                    "type": StrucDocLinkHtml,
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
                    "type": StrucDocFootnote,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "footnoteRef",
                    "type": StrucDocFootnoteRef,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "renderMultiMedia",
                    "type": StrucDocRenderMultiMedia,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "paragraph",
                    "type": StrucDocParagraph,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "list",
                    "type": StrucDocList,
                    "namespace": "urn:hl7-org:v3",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class StrucDocTr:
    class Meta:
        name = "StrucDoc.Tr"

    th: list[StrucDocTh] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    td: list[StrucDocTd] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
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
    align: StrucDocTrAlign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    char: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    charoff: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: StrucDocTrValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class StrucDocTbody:
    class Meta:
        name = "StrucDoc.Tbody"

    tr: list[StrucDocTr] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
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
    align: StrucDocTbodyAlign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    char: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    charoff: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: StrucDocTbodyValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class StrucDocTfoot:
    class Meta:
        name = "StrucDoc.Tfoot"

    tr: list[StrucDocTr] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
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
    align: StrucDocTfootAlign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    char: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    charoff: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: StrucDocTfootValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class StrucDocThead:
    class Meta:
        name = "StrucDoc.Thead"

    tr: list[StrucDocTr] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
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
    align: StrucDocTheadAlign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    char: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    charoff: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: StrucDocTheadValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class StrucDocTable:
    class Meta:
        name = "StrucDoc.Table"

    caption: StrucDocCaption | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    col: list[StrucDocCol] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    colgroup: list[StrucDocColgroup] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    thead: StrucDocThead | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    tfoot: StrucDocTfoot | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    tbody: list[StrucDocTbody] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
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
    summary: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    width: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    border: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    frame: StrucDocTableFrame | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rules: StrucDocTableRules | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cellspacing: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cellpadding: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

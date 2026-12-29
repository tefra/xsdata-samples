from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_dig_sig_blob import CtDigSigBlob
from ooxml.models.ct_vector_lpstr import CtVectorLpstr
from ooxml.models.ct_vector_variant import CtVectorVariant

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
)


@dataclass(kw_only=True)
class CtProperties2:
    class Meta:
        name = "CT_Properties"

    template: str | None = field(
        default=None,
        metadata={
            "name": "Template",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    manager: str | None = field(
        default=None,
        metadata={
            "name": "Manager",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    company: str | None = field(
        default=None,
        metadata={
            "name": "Company",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    pages: int | None = field(
        default=None,
        metadata={
            "name": "Pages",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    words: int | None = field(
        default=None,
        metadata={
            "name": "Words",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    characters: int | None = field(
        default=None,
        metadata={
            "name": "Characters",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    presentation_format: str | None = field(
        default=None,
        metadata={
            "name": "PresentationFormat",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    lines: int | None = field(
        default=None,
        metadata={
            "name": "Lines",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    paragraphs: int | None = field(
        default=None,
        metadata={
            "name": "Paragraphs",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    slides: int | None = field(
        default=None,
        metadata={
            "name": "Slides",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    notes: int | None = field(
        default=None,
        metadata={
            "name": "Notes",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    total_time: int | None = field(
        default=None,
        metadata={
            "name": "TotalTime",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    hidden_slides: int | None = field(
        default=None,
        metadata={
            "name": "HiddenSlides",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    mmclips: int | None = field(
        default=None,
        metadata={
            "name": "MMClips",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    scale_crop: bool | None = field(
        default=None,
        metadata={
            "name": "ScaleCrop",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    heading_pairs: CtVectorVariant | None = field(
        default=None,
        metadata={
            "name": "HeadingPairs",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    titles_of_parts: CtVectorLpstr | None = field(
        default=None,
        metadata={
            "name": "TitlesOfParts",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    links_up_to_date: bool | None = field(
        default=None,
        metadata={
            "name": "LinksUpToDate",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    characters_with_spaces: int | None = field(
        default=None,
        metadata={
            "name": "CharactersWithSpaces",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    shared_doc: bool | None = field(
        default=None,
        metadata={
            "name": "SharedDoc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    hyperlink_base: str | None = field(
        default=None,
        metadata={
            "name": "HyperlinkBase",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    hlinks: CtVectorVariant | None = field(
        default=None,
        metadata={
            "name": "HLinks",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    hyperlinks_changed: bool | None = field(
        default=None,
        metadata={
            "name": "HyperlinksChanged",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    dig_sig: CtDigSigBlob | None = field(
        default=None,
        metadata={
            "name": "DigSig",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    application: str | None = field(
        default=None,
        metadata={
            "name": "Application",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    app_version: str | None = field(
        default=None,
        metadata={
            "name": "AppVersion",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )
    doc_security: int | None = field(
        default=None,
        metadata={
            "name": "DocSecurity",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
        },
    )

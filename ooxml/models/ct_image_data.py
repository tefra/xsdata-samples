from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtImageData:
    class Meta:
        name = "CT_ImageData"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    src: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cropleft: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    croptop: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cropright: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cropbottom: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    gain: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    blacklevel: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    gamma: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    grayscale: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bilevel: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    chromakey: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    embosscolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    recolortarget: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    althref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    oleid: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    detectmouseclick: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    movie: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    relid: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    schemas_openxmlformats_org_office_document_2006_relationships_id: (
        str | None
    ) = field(
        default=None,
        metadata={
            "name": "id",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    pict: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    schemas_openxmlformats_org_office_document_2006_relationships_href: (
        str | None
    ) = field(
        default=None,
        metadata={
            "name": "href",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from ooxml.models.fill_1 import Fill1
from ooxml.models.st_fill_method import StFillMethod
from ooxml.models.st_fill_type_2 import StFillType2
from ooxml.models.st_image_aspect import StImageAspect
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtFill3:
    class Meta:
        name = "CT_Fill"

    fill: Fill1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: StFillType2 | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    on: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    opacity: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color2: str | None = field(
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
    size: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    origin: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    position: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    aspect: StImageAspect | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    colors: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    angle: Decimal | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    alignshape: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    focus: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    focussize: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    focusposition: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    method: StFillMethod | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    detectmouseclick: StTrueFalse | None = field(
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
    opacity2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    recolor: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rotate: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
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
    relid: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )

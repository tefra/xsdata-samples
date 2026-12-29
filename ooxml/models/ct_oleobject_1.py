from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_oledraw_aspect import StOledrawAspect
from ooxml.models.st_oletype import StOletype
from ooxml.models.st_oleupdate_mode import StOleupdateMode
from ooxml.models.st_true_false_blank import StTrueFalseBlank

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtOleobject1:
    class Meta:
        name = "CT_OLEObject"

    link_type: str | None = field(
        default=None,
        metadata={
            "name": "LinkType",
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    locked_field: StTrueFalseBlank | None = field(
        default=None,
        metadata={
            "name": "LockedField",
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    field_codes: str | None = field(
        default=None,
        metadata={
            "name": "FieldCodes",
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    type_value: StOletype | None = field(
        default=None,
        metadata={
            "name": "Type",
            "type": "Attribute",
        },
    )
    prog_id: str | None = field(
        default=None,
        metadata={
            "name": "ProgID",
            "type": "Attribute",
        },
    )
    shape_id: str | None = field(
        default=None,
        metadata={
            "name": "ShapeID",
            "type": "Attribute",
        },
    )
    draw_aspect: StOledrawAspect | None = field(
        default=None,
        metadata={
            "name": "DrawAspect",
            "type": "Attribute",
        },
    )
    object_id: str | None = field(
        default=None,
        metadata={
            "name": "ObjectID",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    update_mode: StOleupdateMode | None = field(
        default=None,
        metadata={
            "name": "UpdateMode",
            "type": "Attribute",
        },
    )

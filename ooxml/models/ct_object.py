from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_control_1 import CtControl1
from ooxml.models.ct_drawing_3 import CtDrawing3
from ooxml.models.ct_object_embed import CtObjectEmbed
from ooxml.models.ct_object_link import CtObjectLink
from ooxml.models.ct_rel_2 import CtRel2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtObject:
    class Meta:
        name = "CT_Object"

    schemas_microsoft_com_vml_element_or_schemas_microsoft_com_office_office_element: list[
        object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": (
                        "urn:schemas-microsoft-com:vml urn:schemas-microsoft-"
                        "com:office:office"
                    ),
                },
            ),
        },
    )
    drawing: CtDrawing3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: CtControl1 | CtObjectLink | CtObjectEmbed | CtRel2 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "control",
                    "type": CtControl1,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "objectLink",
                    "type": CtObjectLink,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "objectEmbed",
                    "type": CtObjectEmbed,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "movie",
                    "type": CtRel2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
    dxa_orig: int | str | None = field(
        default=None,
        metadata={
            "name": "dxaOrig",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    dya_orig: int | str | None = field(
        default=None,
        metadata={
            "name": "dyaOrig",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )

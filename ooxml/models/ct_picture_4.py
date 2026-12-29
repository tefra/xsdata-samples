from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_control_1 import CtControl1
from ooxml.models.ct_rel_2 import CtRel2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPicture4:
    class Meta:
        name = "CT_Picture"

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
    movie: CtRel2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    control: CtControl1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )

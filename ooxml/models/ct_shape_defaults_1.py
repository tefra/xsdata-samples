from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtShapeDefaults1:
    class Meta:
        name = "CT_ShapeDefaults"

    schemas_microsoft_com_office_office_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )

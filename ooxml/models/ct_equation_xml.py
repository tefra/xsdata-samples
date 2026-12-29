from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtEquationXml:
    class Meta:
        name = "CT_EquationXml"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    content_type: str | None = field(
        default=None,
        metadata={
            "name": "contentType",
            "type": "Attribute",
        },
    )

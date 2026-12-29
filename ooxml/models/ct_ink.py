from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtInk:
    class Meta:
        name = "CT_Ink"

    i: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    annotation: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    content_type: str | None = field(
        default=None,
        metadata={
            "name": "contentType",
            "type": "Attribute",
        },
    )

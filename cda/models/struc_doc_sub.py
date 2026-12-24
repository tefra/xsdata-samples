from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class StrucDocSub:
    class Meta:
        name = "StrucDoc.Sub"

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )

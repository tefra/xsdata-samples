from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtClipPath:
    class Meta:
        name = "CT_ClipPath"

    v: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        }
    )

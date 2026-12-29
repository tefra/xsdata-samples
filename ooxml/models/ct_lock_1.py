from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_lock import StLock

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtLock1:
    class Meta:
        name = "CT_Lock"

    val: StLock | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )

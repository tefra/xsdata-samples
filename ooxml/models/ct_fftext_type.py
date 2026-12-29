from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_fftext_type import StFftextType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFftextType:
    class Meta:
        name = "CT_FFTextType"

    val: StFftextType = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )

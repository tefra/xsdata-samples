from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ext import StExt
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtSkew:
    class Meta:
        name = "CT_Skew"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    on: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    offset: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    origin: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    matrix: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

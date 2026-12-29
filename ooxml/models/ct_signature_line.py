from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ext import StExt
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtSignatureLine:
    class Meta:
        name = "CT_SignatureLine"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    issignatureline: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        },
    )
    provid: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        },
    )
    signinginstructionsset: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    allowcomments: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    showsigndate: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    suggestedsigner: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    suggestedsigner2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    suggestedsigneremail: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    signinginstructions: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    addlxml: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sigprovurl: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

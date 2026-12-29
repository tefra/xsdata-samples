from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_proxy import CtProxy
from ooxml.models.st_how import StHow
from ooxml.models.st_rtype import StRtype

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtR3:
    class Meta:
        name = "CT_R"

    proxy: list[CtProxy] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    type_value: StRtype | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    how: StHow | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    idref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

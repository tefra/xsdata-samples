from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.struc_doc_col import StrucDocCol
from cda.models.struc_doc_colgroup_align import StrucDocColgroupAlign
from cda.models.struc_doc_colgroup_valign import StrucDocColgroupValign

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class StrucDocColgroup:
    class Meta:
        name = "StrucDoc.Colgroup"

    col: list[StrucDocCol] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "name": "ID",
            "type": "Attribute",
            "id": True,
        },
    )
    language: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    style_code: list[str] = field(
        default_factory=list,
        metadata={
            "name": "styleCode",
            "type": "Attribute",
            "tokens": True,
        },
    )
    span: str = field(
        default="1",
        metadata={
            "type": "Attribute",
        },
    )
    width: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    align: StrucDocColgroupAlign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    char: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    charoff: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: StrucDocColgroupValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

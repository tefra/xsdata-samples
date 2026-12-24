from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.code_type import CodeType
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Category(CodeType):
    """
    A gml:Category has an optional XML attribute codeSpace, whose value is
    a URI which identifies a dictionary, codelist or authority for the
    term.
    """

    class Meta:
        nillable = True
        namespace = "http://www.opengis.net/gml/3.2"

    value: str | None = field(
        metadata={
            "nillable": True,
        }
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )

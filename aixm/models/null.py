from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Null:
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"

    value: str | NilReasonEnumerationValue = field(
        metadata={
            "pattern": r"other:\w{2,}",
        }
    )

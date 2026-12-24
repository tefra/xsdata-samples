from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.local_name import LocalName
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class LocalNamePropertyType:
    class Meta:
        name = "LocalName_PropertyType"

    local_name: LocalName | None = field(
        default=None,
        metadata={
            "name": "LocalName",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gco",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )

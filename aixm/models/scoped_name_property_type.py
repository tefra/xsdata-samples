from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.scoped_name import ScopedName

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class ScopedNamePropertyType:
    class Meta:
        name = "ScopedName_PropertyType"

    scoped_name: ScopedName | None = field(
        default=None,
        metadata={
            "name": "ScopedName",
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

from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.local_name import LocalName
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.scoped_name import ScopedName

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class GenericNamePropertyType:
    class Meta:
        name = "GenericName_PropertyType"

    scoped_name_or_local_name: ScopedName | LocalName | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ScopedName",
                    "type": ScopedName,
                    "namespace": "http://www.isotc211.org/2005/gco",
                },
                {
                    "name": "LocalName",
                    "type": LocalName,
                    "namespace": "http://www.isotc211.org/2005/gco",
                },
            ),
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

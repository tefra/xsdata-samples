from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractAixmpropertyType:
    """
    It provides a basis for deriving AIXM feature/object properties.

    It defines the nilReason attribute and currently, it is only used for
    properties that are derived from association with an AIM object.
    """

    class Meta:
        name = "AbstractAIXMPropertyType"

    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )

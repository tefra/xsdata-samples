from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.type_of_nested_quay_enumeration import (
    TypeOfNestedQuayEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class QuayType:
    """
    Indicates the type of a nested QUAY in case of detailed STOP PLACE
    models.

    A QUAY may be part of a group of QUAYs, or may be divided into sectors,
    i.e., smaller sub-QUAYs. (since SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: TypeOfNestedQuayEnumeration = field()

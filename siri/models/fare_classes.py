from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.fare_class_enumeration import FareClassEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FareClasses:
    """
    List of FARE CLASSes. (since SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: list[FareClassEnumeration] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )

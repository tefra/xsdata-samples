from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accessibility_enumeration import AccessibilityEnumeration
from siri.models.accessibility_structure import AccessibilityStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


@dataclass(kw_only=True)
class AudibleSignalsAvailable(AccessibilityStructure):
    """
    Whether a PLACE / SITE ELEMENT is wheelchair accessible.

    Default is 'false'.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/acsb"

    value: AccessibilityEnumeration = field(
        default=AccessibilityEnumeration.FALSE
    )

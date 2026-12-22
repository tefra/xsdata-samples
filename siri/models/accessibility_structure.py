from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accessibility_enumeration import AccessibilityEnumeration

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


@dataclass(kw_only=True)
class AccessibilityStructure:
    """
    Type for accessibility.
    """

    value: AccessibilityEnumeration = field()

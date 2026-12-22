from __future__ import annotations

from dataclasses import dataclass

from siri.models.accessibility_structure import AccessibilityStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


@dataclass(kw_only=True)
class EscalatorFreeAccess(AccessibilityStructure):
    """
    Whether a PLACE / SITE ELEMENT has escalator free access.

    Default is 'unknown'.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/acsb"

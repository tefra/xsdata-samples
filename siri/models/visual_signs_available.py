from __future__ import annotations

from dataclasses import dataclass

from siri.models.accessibility_structure import AccessibilityStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


@dataclass(kw_only=True)
class VisualSignsAvailable(AccessibilityStructure):
    """
    Whether a PLACE / SITE ELEMENT has Visual signals available for the
    visually impaired.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/acsb"

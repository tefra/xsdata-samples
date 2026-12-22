from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.user_need_structure import UserNeedStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AccessibilityNeedsFilterStructure:
    """
    Type for information about Accessibility Facilities status.

    :ivar user_need: User need to be monitored.
    """

    user_need: list[UserNeedStructure] = field(
        default_factory=list,
        metadata={
            "name": "UserNeed",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )

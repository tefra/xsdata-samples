from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractTopicPermissionStructure:
    """
    Type for Abstract Permission Topic.

    :ivar allow: Whether the participant may access this topic. Default
        is 'true'.
    """

    allow: bool = field(
        default=True,
        metadata={
            "name": "Allow",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

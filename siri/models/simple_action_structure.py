from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.action_status_enumeration import ActionStatusEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SimpleActionStructure:
    """
    Type for list of SITUATIONs.

    :ivar action_status: Processing Status of action at time of
        SITUATION publication. Default is 'open'.
    """

    action_status: ActionStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "ActionStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "open",
        },
    )

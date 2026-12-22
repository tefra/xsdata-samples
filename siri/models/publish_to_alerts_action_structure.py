from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.pushed_action_structure import PushedActionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PublishToAlertsActionStructure(PushedActionStructure):
    """
    Type for Action Publish SITUATION To Alert channel.

    :ivar by_email: Send as email alert.
    :ivar by_mobile: Send as mobile alert by SMS or WAP push.
    """

    by_email: bool | None = field(
        default=None,
        metadata={
            "name": "ByEmail",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    by_mobile: bool | None = field(
        default=None,
        metadata={
            "name": "ByMobile",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.pushed_action_structure import PushedActionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NotifyBySmsActionStructure(PushedActionStructure):
    """
    Type for Notify an individual user by SMS.

    :ivar phone: MSISDN of user to which to send messages.
    :ivar premium: Whether content is flagged as subject to premium
        charge. Default is 'false'.
    """

    phone: str | None = field(
        default=None,
        metadata={
            "name": "Phone",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    premium: bool | None = field(
        default=None,
        metadata={
            "name": "Premium",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )

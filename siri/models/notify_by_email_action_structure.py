from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.pushed_action_structure import PushedActionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NotifyByEmailActionStructure(PushedActionStructure):
    """
    Type for Notify a named workgroup or individual user by email.

    :ivar email: Email address to which notice should be sent.
    """

    email: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

from __future__ import annotations

from dataclasses import dataclass

from siri.models.notify_by_email_action_structure import (
    NotifyByEmailActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NotifyByEmailAction(NotifyByEmailActionStructure):
    """
    Action: Publish SITUATION to a named workgroup or individual user by
    email.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

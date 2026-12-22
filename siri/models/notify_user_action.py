from __future__ import annotations

from dataclasses import dataclass

from siri.models.notify_user_action_structure import NotifyUserActionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NotifyUserAction(NotifyUserActionStructure):
    """
    Action: Publish SITUATION To User by other means.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

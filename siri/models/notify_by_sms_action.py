from __future__ import annotations

from dataclasses import dataclass

from siri.models.notify_by_sms_action_structure import (
    NotifyBySmsActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NotifyBySmsAction(NotifyBySmsActionStructure):
    """
    Action: Publish SITUATION to an individual user by SMS.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

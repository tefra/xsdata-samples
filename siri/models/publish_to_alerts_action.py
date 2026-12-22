from __future__ import annotations

from dataclasses import dataclass

from siri.models.publish_to_alerts_action_structure import (
    PublishToAlertsActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PublishToAlertsAction(PublishToAlertsActionStructure):
    """
    Action: Publish SITUATION To Alert channel.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

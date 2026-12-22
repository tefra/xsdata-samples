from __future__ import annotations

from dataclasses import dataclass

from siri.models.publish_to_web_action_structure import (
    PublishToWebActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PublishToWebAction(PublishToWebActionStructure):
    """
    Action: Publish SITUATION To Web channel.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

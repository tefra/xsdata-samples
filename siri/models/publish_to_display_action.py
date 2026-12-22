from __future__ import annotations

from dataclasses import dataclass

from siri.models.publish_to_display_action_structure import (
    PublishToDisplayActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PublishToDisplayAction(PublishToDisplayActionStructure):
    """
    Action: Publish SITUATION To Display channel.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

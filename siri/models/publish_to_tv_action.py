from __future__ import annotations

from dataclasses import dataclass

from siri.models.publish_to_tv_action_structure import (
    PublishToTvActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PublishToTvAction(PublishToTvActionStructure):
    """
    Action: Publish SITUATION To TV channel.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

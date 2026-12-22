from __future__ import annotations

from dataclasses import dataclass

from siri.models.publish_to_mobile_action_structure import (
    PublishToMobileActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PublishToMobileAction(PublishToMobileActionStructure):
    """
    Action: Publish SITUATION To Mobile Applications.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

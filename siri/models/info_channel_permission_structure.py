from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_topic_permission_structure import (
    AbstractTopicPermissionStructure,
)
from siri.models.info_channel_ref_structure import InfoChannelRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InfoChannelPermissionStructure(AbstractTopicPermissionStructure):
    """
    Type for Info Channel Permission.

    :ivar info_channel_ref: Reference to an Info Channel to which
        permission applies.
    """

    info_channel_ref: InfoChannelRefStructure = field(
        metadata={
            "name": "InfoChannelRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )

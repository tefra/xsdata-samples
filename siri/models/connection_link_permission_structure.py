from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_topic_permission_structure import (
    AbstractTopicPermissionStructure,
)
from siri.models.connection_link_ref_structure import (
    ConnectionLinkRefStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionLinkPermissionStructure(AbstractTopicPermissionStructure):
    """
    Type for CONNECTION link Permission.

    :ivar connection_link_ref: Reference to a CONNECTION link for which
        permission is made.
    """

    connection_link_ref: ConnectionLinkRefStructure = field(
        metadata={
            "name": "ConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )

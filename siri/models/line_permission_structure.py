from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_topic_permission_structure import (
    AbstractTopicPermissionStructure,
)
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.line_ref_structure import LineRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LinePermissionStructure(AbstractTopicPermissionStructure):
    """
    Type for Line Permission.

    :ivar line_ref: Reference to a LINE. whose data participant is
        allowed to access.
    :ivar direction_ref: Reference to a DIRECTION of LINE. that
        participant is allowed to access.
    """

    line_ref: LineRefStructure = field(
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    direction_ref: list[DirectionRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "DirectionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

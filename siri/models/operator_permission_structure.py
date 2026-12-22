from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_topic_permission_structure import (
    AbstractTopicPermissionStructure,
)
from siri.models.operator_ref_structure import OperatorRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class OperatorPermissionStructure(AbstractTopicPermissionStructure):
    """
    Type for OPERATOR Permission.

    :ivar operator_ref: Reference to an OPERATOR whose data participant
        is allowed to access.
    """

    operator_ref: OperatorRefStructure = field(
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )

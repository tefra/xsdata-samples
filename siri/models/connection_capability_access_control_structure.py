from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capability_access_control_structure import (
    CapabilityAccessControlStructure,
)
from siri.models.check_connection_link_ref import CheckConnectionLinkRef
from siri.models.check_line_ref import CheckLineRef
from siri.models.check_operator_ref import CheckOperatorRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionCapabilityAccessControlStructure(
    CapabilityAccessControlStructure
):
    """
    Abstract type for capability access control.

    :ivar check_operator_ref:
    :ivar check_line_ref:
    :ivar check_connection_link_ref: If access control is supported,
        whether access control by CONNECTION LINK is supported. Default
        is 'true'.
    """

    check_operator_ref: CheckOperatorRef | None = field(
        default=None,
        metadata={
            "name": "CheckOperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    check_line_ref: CheckLineRef | None = field(
        default=None,
        metadata={
            "name": "CheckLineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    check_connection_link_ref: CheckConnectionLinkRef | None = field(
        default=None,
        metadata={
            "name": "CheckConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

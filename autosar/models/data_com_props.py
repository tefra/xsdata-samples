from __future__ import annotations

from dataclasses import dataclass, field

from .data_consistency_policy_enum import DataConsistencyPolicyEnum
from .send_indication_enum import SendIndicationEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DataComProps:
    """
    Represents a single resource required or provided by a CP Software
    Cluster which relates to the port based communication on VFB level.

    :ivar data_consistency_policy: This attribute defines requirements
        on the data consistency mechanism in the cross cluster
        communication. If the attribute is not set, the default value
        consistencyMechanismRequired applies.
    :ivar send_indication: Send indication behavior for last-is-the best
        data communication.
    :ivar s: Checksum calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine if
        an ArObject has changed. The checksum has no semantic meaning
        for an AUTOSAR model and there is no requirement for AUTOSAR
        tools to manage the checksum.
    :ivar t: Timestamp calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine
        the last change of an ArObject. The timestamp has no semantic
        meaning for an AUTOSAR model and there is no requirement for
        AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "DATA-COM-PROPS"

    data_consistency_policy: DataConsistencyPolicyEnum | None = field(
        default=None,
        metadata={
            "name": "DATA-CONSISTENCY-POLICY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    send_indication: SendIndicationEnum | None = field(
        default=None,
        metadata={
            "name": "SEND-INDICATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    s: str | None = field(
        default=None,
        metadata={
            "name": "S",
            "type": "Attribute",
        },
    )
    t: str | None = field(
        default=None,
        metadata={
            "name": "T",
            "type": "Attribute",
            "pattern": r"^(?:([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?)$",
        },
    )

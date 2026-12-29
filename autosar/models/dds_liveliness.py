from __future__ import annotations

from dataclasses import dataclass, field

from .dds_liveness_kind_enum import DdsLivenessKindEnum
from .float_mod import Float

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DdsLiveliness:
    """
    Describes the DDS LIVELINESS QoS policy.

    :ivar liveliness_lease_duration: See "LIVELINESS" chapter of DDS.

        Time given in seconds.
    :ivar liveness_kind: See "LIVELINESS" chapter of DDS.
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
        name = "DDS-LIVELINESS"

    liveliness_lease_duration: Float | None = field(
        default=None,
        metadata={
            "name": "LIVELINESS-LEASE-DURATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    liveness_kind: DdsLivenessKindEnum | None = field(
        default=None,
        metadata={
            "name": "LIVENESS-KIND",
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

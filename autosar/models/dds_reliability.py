from __future__ import annotations

from dataclasses import dataclass, field

from .dds_reliability_kind_enum import DdsReliabilityKindEnum
from .float_mod import Float

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DdsReliability:
    """
    Describes the DDS RELIABILITY QoS policy.

    :ivar reliability_kind: See "RELIABILITY" chapter of DDS.
    :ivar reliability_max_blocking_time: See "RELIABILITY" chapter of
        DDS.

        Time given in seconds.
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
        name = "DDS-RELIABILITY"

    reliability_kind: DdsReliabilityKindEnum | None = field(
        default=None,
        metadata={
            "name": "RELIABILITY-KIND",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    reliability_max_blocking_time: Float | None = field(
        default=None,
        metadata={
            "name": "RELIABILITY-MAX-BLOCKING-TIME",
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

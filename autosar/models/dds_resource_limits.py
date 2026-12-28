from __future__ import annotations

from dataclasses import dataclass, field

from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DdsResourceLimits:
    """
    Describes the DDS RESOURCE_LIMITS QoS policy.

    :ivar max_instances: See "RESOURCE_LIMITS" chapter of DDS.
    :ivar max_samples: See "RESOURCE_LIMITS" chapter of DDS.
    :ivar max_samples_per_instance: See "RESOURCE_LIMITS" chapter of
        DDS.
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
        name = "DDS-RESOURCE-LIMITS"

    max_instances: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-INSTANCES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_samples: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-SAMPLES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_samples_per_instance: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-SAMPLES-PER-INSTANCE",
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

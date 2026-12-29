from __future__ import annotations

from dataclasses import dataclass, field

from .dds_durability_service_history_kind_enum import (
    DdsDurabilityServiceHistoryKindEnum,
)
from .float_mod import Float
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DdsDurabilityService:
    """
    Describes the DDS DURABILITY_SERVICE QoS policy.

    :ivar durability_service_cleanup_delay: See "DURABILITY_SERVICE"
        chapter in DDS.

        Time given in seconds.
    :ivar durability_service_history_depth: See "DURABILITY_SERVICE"
        chapter in DDS.
    :ivar durability_service_history_kind: See "DURABILITY_SERVICE"
        chapter in DDS.
    :ivar durability_service_max_instances: See "DURABILITY_SERVICE"
        chapter in DDS.
    :ivar durability_service_max_samples: See "DURABILITY_SERVICE"
        chapter in DDS.
    :ivar durability_service_max_samples_per_instance: See
        "DURABILITY_SERVICE" chapter in DDS.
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
        name = "DDS-DURABILITY-SERVICE"

    durability_service_cleanup_delay: Float | None = field(
        default=None,
        metadata={
            "name": "DURABILITY-SERVICE-CLEANUP-DELAY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    durability_service_history_depth: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "DURABILITY-SERVICE-HISTORY-DEPTH",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    durability_service_history_kind: (
        DdsDurabilityServiceHistoryKindEnum | None
    ) = field(
        default=None,
        metadata={
            "name": "DURABILITY-SERVICE-HISTORY-KIND",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    durability_service_max_instances: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "DURABILITY-SERVICE-MAX-INSTANCES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    durability_service_max_samples: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "DURABILITY-SERVICE-MAX-SAMPLES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    durability_service_max_samples_per_instance: PositiveInteger | None = (
        field(
            default=None,
            metadata={
                "name": "DURABILITY-SERVICE-MAX-SAMPLES-PER-INSTANCE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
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

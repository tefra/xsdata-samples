from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .dds_cp_topic_subtypes_enum import DdsCpTopicSubtypesEnum
from .i_signal_subtypes_enum import ISignalSubtypesEnum
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DdsCpISignalToDdsTopicMapping:
    """
    Mapping of an ISignal to a DdsTopic.

    :ivar dds_topic_ref: Reference to the DdsTopic.
    :ivar i_signal_ref: Reference to the ISignal.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        SystemMapping.ddsISignalToTopicMapping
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
        name = "DDS-CP-I-SIGNAL-TO-DDS-TOPIC-MAPPING"

    dds_topic_ref: DdsCpISignalToDdsTopicMapping.DdsTopicRef | None = field(
        default=None,
        metadata={
            "name": "DDS-TOPIC-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    i_signal_ref: DdsCpISignalToDdsTopicMapping.ISignalRef | None = field(
        default=None,
        metadata={
            "name": "I-SIGNAL-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    variation_point: VariationPoint | None = field(
        default=None,
        metadata={
            "name": "VARIATION-POINT",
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

    @dataclass(kw_only=True)
    class DdsTopicRef(Ref):
        dest: DdsCpTopicSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ISignalRef(Ref):
        dest: ISignalSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .dds_cp_qos_profile_subtypes_enum import DdsCpQosProfileSubtypesEnum
from .dds_cp_topic_subtypes_enum import DdsCpTopicSubtypesEnum
from .pdu_triggering_subtypes_enum import PduTriggeringSubtypesEnum
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DdsCpServiceInstanceEvent:
    """
    This element represents an event as part of the Provided Service
    Instance.

    :ivar dds_event_qos_profile_ref: Reference to the QOS Profile used
        for this Event.
    :ivar dds_event_ref: Reference to the PduTriggerung used for the
        upper layer transport of this DdsEvent message.
    :ivar dds_event_topic_ref: Reference to the DDS Topic used for this
        Event.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        DdsCpConsumedServiceInstance.consumedDdsServiceEvent Applicable
        for:
        DdsCpProvidedServiceInstance.providedDdsServiceInstanceEvent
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
        name = "DDS-CP-SERVICE-INSTANCE-EVENT"

    dds_event_qos_profile_ref: (
        DdsCpServiceInstanceEvent.DdsEventQosProfileRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DDS-EVENT-QOS-PROFILE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dds_event_ref: DdsCpServiceInstanceEvent.DdsEventRef | None = field(
        default=None,
        metadata={
            "name": "DDS-EVENT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dds_event_topic_ref: DdsCpServiceInstanceEvent.DdsEventTopicRef | None = (
        field(
            default=None,
            metadata={
                "name": "DDS-EVENT-TOPIC-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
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
    class DdsEventQosProfileRef(Ref):
        dest: DdsCpQosProfileSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class DdsEventRef(Ref):
        dest: PduTriggeringSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class DdsEventTopicRef(Ref):
        dest: DdsCpTopicSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

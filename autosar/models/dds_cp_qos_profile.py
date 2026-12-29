from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .category_string import CategoryString
from .dds_deadline import DdsDeadline
from .dds_destination_order import DdsDestinationOrder
from .dds_durability import DdsDurability
from .dds_durability_service import DdsDurabilityService
from .dds_history import DdsHistory
from .dds_latency_budget import DdsLatencyBudget
from .dds_lifespan import DdsLifespan
from .dds_liveliness import DdsLiveliness
from .dds_ownership import DdsOwnership
from .dds_ownership_strength import DdsOwnershipStrength
from .dds_reliability import DdsReliability
from .dds_resource_limits import DdsResourceLimits
from .dds_topic_data import DdsTopicData
from .dds_transport_priority import DdsTransportPriority
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .short_name_fragment import ShortNameFragment

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DdsCpQosProfile:
    """
    Definition of a DDS QOS Profile.

    :ivar short_name: This specifies an identifying shortName for the
        object. It needs to be unique within its context and is intended
        for humans but even more for technical reference.
    :ivar short_name_fragments: This specifies how the
        Referrable.shortName is composed of several shortNameFragments.
    :ivar long_name: This specifies the long name of the object. Long
        name is targeted to human readers and acts like a headline.
    :ivar desc: This represents a general but brief (one paragraph)
        description what the object in question is about. It is only one
        paragraph! Desc is intended to be collected into overview
        tables. This property helps a human reader to identify the
        object in question.

        More elaborate documentation, (in particular how the object is
        built or used) should go to "introduction".
    :ivar category: The category is a keyword that specializes the
        semantics of the Identifiable. It affects the expected existence
        of attributes and the applicability of constraints.
    :ivar admin_data: This represents the administrative data for the
        identifiable object.
    :ivar introduction: This represents more information about how the
        object in question is built or is used. Therefore it is a
        DocumentationBlock.
    :ivar annotations: Possibility to provide additional notes while
        defining a model element (e.g. the ECU Configuration Parameter
        Values). These are not intended as documentation but are mere
        design notes.
    :ivar deadline: Defines the DDS DEADLINE QoS policy.
    :ivar destination_order: Defines the DDS DESTINATION_ORDER QoS
        policy.
    :ivar durability: Defines the DDS DURABILITY QoS policy.
    :ivar durability_service: Defines the DDS DURABILITY_SERVICE QoS
        policy.
    :ivar history: Defines the DDS HISTORY QoS policy.
    :ivar latency_budget: Defines the DDS LATENCY_BUDGET QoS policy.
    :ivar lifespan: Defines the DDS LIFESPAN QoS policy.
    :ivar liveliness: Defines the DDS LIVELINESS QoS policy.
    :ivar ownership: Defines the DDS OWNERSHIP QoS policy.
    :ivar ownership_strength: Defines the DDS OWNERSHIP_STRENGTH QoS
        policy.
    :ivar reliability: Defines the DDS RELIABILITY QoS policy.
    :ivar resource_limits: Defines the DDS RESOURCE_LIMITS QoS policy.
    :ivar topic_data: Defines the DDS TOPIC_DATA QoS policy.
    :ivar transport_priority: Defines the DDS TRANSPORT_PRIORITY QoS
        policy.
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
    :ivar uuid: The purpose of this attribute is to provide a globally
        unique identifier for an instance of a meta-class. The values of
        this attribute should be globally unique strings prefixed by the
        type of identifier. For example, to include a DCE UUID as
        defined by The Open Group, the UUID would be preceded by "DCE:".
        The values of this attribute may be used to support merging of
        different AUTOSAR models. The form of the UUID (Universally
        Unique Identifier) is taken from a standard defined by the Open
        Group (was Open Software Foundation). This standard is widely
        used, including by Microsoft for COM (GUIDs) and by many
        companies for DCE, which is based on CORBA. The method for
        generating these 128-bit IDs is published in the standard and
        the effectiveness and uniqueness of the IDs is not in practice
        disputed. If the id namespace is omitted, DCE is assumed. An
        example is "DCE:2fac1234-31f8-11b4-a222-08002b34c003". The uuid
        attribute has no semantic meaning for an AUTOSAR model and there
        is no requirement for AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "DDS-CP-QOS-PROFILE"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: DdsCpQosProfile.ShortNameFragments | None = field(
        default=None,
        metadata={
            "name": "SHORT-NAME-FRAGMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    long_name: MultilanguageLongName | None = field(
        default=None,
        metadata={
            "name": "LONG-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    desc: MultiLanguageOverviewParagraph | None = field(
        default=None,
        metadata={
            "name": "DESC",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    category: CategoryString | None = field(
        default=None,
        metadata={
            "name": "CATEGORY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    admin_data: AdminData | None = field(
        default=None,
        metadata={
            "name": "ADMIN-DATA",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    introduction: DocumentationBlock | None = field(
        default=None,
        metadata={
            "name": "INTRODUCTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    annotations: DdsCpQosProfile.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    deadline: DdsDeadline | None = field(
        default=None,
        metadata={
            "name": "DEADLINE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    destination_order: DdsDestinationOrder | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-ORDER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    durability: DdsDurability | None = field(
        default=None,
        metadata={
            "name": "DURABILITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    durability_service: DdsDurabilityService | None = field(
        default=None,
        metadata={
            "name": "DURABILITY-SERVICE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    history: DdsHistory | None = field(
        default=None,
        metadata={
            "name": "HISTORY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    latency_budget: DdsLatencyBudget | None = field(
        default=None,
        metadata={
            "name": "LATENCY-BUDGET",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    lifespan: DdsLifespan | None = field(
        default=None,
        metadata={
            "name": "LIFESPAN",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    liveliness: DdsLiveliness | None = field(
        default=None,
        metadata={
            "name": "LIVELINESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ownership: DdsOwnership | None = field(
        default=None,
        metadata={
            "name": "OWNERSHIP",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ownership_strength: DdsOwnershipStrength | None = field(
        default=None,
        metadata={
            "name": "OWNERSHIP-STRENGTH",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    reliability: DdsReliability | None = field(
        default=None,
        metadata={
            "name": "RELIABILITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    resource_limits: DdsResourceLimits | None = field(
        default=None,
        metadata={
            "name": "RESOURCE-LIMITS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    topic_data: DdsTopicData | None = field(
        default=None,
        metadata={
            "name": "TOPIC-DATA",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transport_priority: DdsTransportPriority | None = field(
        default=None,
        metadata={
            "name": "TRANSPORT-PRIORITY",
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
    uuid: str | None = field(
        default=None,
        metadata={
            "name": "UUID",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class ShortNameFragments:
        short_name_fragment: list[ShortNameFragment] = field(
            default_factory=list,
            metadata={
                "name": "SHORT-NAME-FRAGMENT",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class Annotations:
        annotation: list[Annotation] = field(
            default_factory=list,
            metadata={
                "name": "ANNOTATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

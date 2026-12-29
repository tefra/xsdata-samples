from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .any_version_string import AnyVersionString
from .application_endpoint_ref_conditional import (
    ApplicationEndpointRefConditional,
)
from .category_string import CategoryString
from .dds_cp_qos_profile_subtypes_enum import DdsCpQosProfileSubtypesEnum
from .dds_cp_service_instance_event import DdsCpServiceInstanceEvent
from .dds_cp_service_instance_operation import DdsCpServiceInstanceOperation
from .dds_cp_topic_subtypes_enum import DdsCpTopicSubtypesEnum
from .dds_discovery_type_enum import DdsDiscoveryTypeEnum
from .dds_resource_identifier_type_enum import DdsResourceIdentifierTypeEnum
from .dds_service_instance_event_cp import DdsServiceInstanceEventCp
from .dds_service_instance_field_cp import DdsServiceInstanceFieldCp
from .dds_service_instance_operation_cp import DdsServiceInstanceOperationCp
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .pdu_activation_routing_group import PduActivationRoutingGroup
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .so_ad_routing_group_subtypes_enum import SoAdRoutingGroupSubtypesEnum
from .string import String
from .tag_with_optional_value import TagWithOptionalValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DdsCpConsumedServiceInstance:
    """
    This meta-class represents the ability to describe the existence and
    configuration of a consumed (required) service instance in a concrete
    implementation on top of DDS.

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
    :ivar capability_records: A sequence of records to store arbitrary
        name/value pairs conveying additional information about the
        named service.
    :ivar major_version: Major Version of the ServiceInterface. Value
        can be set to a number that represents the Major Version of the
        service.
    :ivar method_activation_routing_groups: The ServiceDiscovery module
        is able to activate and deactivate the PDU routing for
        ClientServerOperations (SOME/IP methods). The upper multiplicity
        of this role has been increased to * due to resolving an
        atpVariation stereotype. The previous value was 1.
    :ivar routing_group_refs: The ServiceDiscovery module is able to
        activate and deactivate the PDU routing from and to
        TCP/IP-sockets.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        ServiceInstanceCollectionSet.serviceInstance Not Applicable for:
        ApplicationEndpoint.consumedServiceInstance Not Applicable for:
        ApplicationEndpoint.providedServiceInstance
    :ivar dds_field_reply_topic_ref: Reference to the DdsTopic used as
        fragment for the topic name of field setters.
    :ivar dds_field_request_topic_ref: Reference to the DdsTopic used as
        fragment for the topic name of field getters.
    :ivar dds_method_reply_topic_ref: Reference to the DdsTopic used as
        fragment for the topic name of method replies.
    :ivar dds_method_request_topic_ref: Reference to the DdsTopic used
        as fragment for the topic name of method requests.
    :ivar dds_service_qos_profile_ref: Reference to the QOS Profile used
        for the service.
    :ivar discovery_type: Defines the discovery scheme for this DDS
        Service Instance.
    :ivar resource_identifier_type: Defines the in-band instance
        identification fields used to discriminate samples related to
        specific Service Instances sharing the same DDS Topics.
    :ivar service_instance_id: Identification number that is used by DDS
        to identify DomainParticipants associated with an instance of
        the service.
    :ivar service_interface_id: Unique Identifier that identifies the
        ServiceInterface in DDS. This Identifier is encoded in the
        USER_DATA QoS of the DomainParticipant associated with the
        Service Instance and its value is propagated by DDS Discovery
        messages.
    :ivar service_minor_version: Minor Version of the Service defined by
        this DdsCpServiceInstance.
    :ivar transport_protocol: This attribute defines which Transport
        Layer Protocol(s) this Instance is intended to use.
    :ivar consumed_dds_operations: Collection of consumed operations.
    :ivar consumed_dds_service_events: Collection of consumed events.
    :ivar consumed_events: Collection of consumed events.
    :ivar consumed_fields: Collection of consumed fields.
    :ivar consumed_operations: Collection of consumed operations.
    :ivar local_unicast_addresses: The local address over which the
        Service is consumed. This property was modified due to
        atpVariation (DirectedAssociationPattern).
    :ivar minor_version: Minor Version of the ServiceInterface. Value
        can be set to a number that represents the Minor Version of the
        searched service or to ANY.
    :ivar required_service_instance_id: This attribute describes the
        required service instance ID.
    :ivar static_remote_multicast_addresses: This reference defines the
        remote multicast address of the Service provider.

        This reference shall ONLY be used if the remote multicast
        address of the server is determined from the configuration and
        not at runtime. This property was modified due to atpVariation
        (DirectedAssociationPattern).
    :ivar static_remote_unicast_addresses: This reference defines the
        remote unicast address of the Service provider.

        This reference shall ONLY be used if the remote unicast address
        of the server is determined from the configuration and not at
        runtime. This property was modified due to atpVariation
        (DirectedAssociationPattern).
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
        name = "DDS-CP-CONSUMED-SERVICE-INSTANCE"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        DdsCpConsumedServiceInstance.ShortNameFragments | None
    ) = field(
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
    annotations: DdsCpConsumedServiceInstance.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    capability_records: (
        DdsCpConsumedServiceInstance.CapabilityRecords | None
    ) = field(
        default=None,
        metadata={
            "name": "CAPABILITY-RECORDS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    major_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAJOR-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    method_activation_routing_groups: (
        DdsCpConsumedServiceInstance.MethodActivationRoutingGroups | None
    ) = field(
        default=None,
        metadata={
            "name": "METHOD-ACTIVATION-ROUTING-GROUPS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    routing_group_refs: (
        DdsCpConsumedServiceInstance.RoutingGroupRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "ROUTING-GROUP-REFS",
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
    dds_field_reply_topic_ref: (
        DdsCpConsumedServiceInstance.DdsFieldReplyTopicRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DDS-FIELD-REPLY-TOPIC-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dds_field_request_topic_ref: (
        DdsCpConsumedServiceInstance.DdsFieldRequestTopicRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DDS-FIELD-REQUEST-TOPIC-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dds_method_reply_topic_ref: (
        DdsCpConsumedServiceInstance.DdsMethodReplyTopicRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DDS-METHOD-REPLY-TOPIC-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dds_method_request_topic_ref: (
        DdsCpConsumedServiceInstance.DdsMethodRequestTopicRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DDS-METHOD-REQUEST-TOPIC-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dds_service_qos_profile_ref: (
        DdsCpConsumedServiceInstance.DdsServiceQosProfileRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DDS-SERVICE-QOS-PROFILE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    discovery_type: DdsDiscoveryTypeEnum | None = field(
        default=None,
        metadata={
            "name": "DISCOVERY-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    resource_identifier_type: DdsResourceIdentifierTypeEnum | None = field(
        default=None,
        metadata={
            "name": "RESOURCE-IDENTIFIER-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    service_instance_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SERVICE-INSTANCE-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    service_interface_id: String | None = field(
        default=None,
        metadata={
            "name": "SERVICE-INTERFACE-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    service_minor_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SERVICE-MINOR-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transport_protocol: String | None = field(
        default=None,
        metadata={
            "name": "TRANSPORT-PROTOCOL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    consumed_dds_operations: (
        DdsCpConsumedServiceInstance.ConsumedDdsOperations | None
    ) = field(
        default=None,
        metadata={
            "name": "CONSUMED-DDS-OPERATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    consumed_dds_service_events: (
        DdsCpConsumedServiceInstance.ConsumedDdsServiceEvents | None
    ) = field(
        default=None,
        metadata={
            "name": "CONSUMED-DDS-SERVICE-EVENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    consumed_events: DdsCpConsumedServiceInstance.ConsumedEvents | None = (
        field(
            default=None,
            metadata={
                "name": "CONSUMED-EVENTS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    consumed_fields: DdsCpConsumedServiceInstance.ConsumedFields | None = (
        field(
            default=None,
            metadata={
                "name": "CONSUMED-FIELDS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    consumed_operations: (
        DdsCpConsumedServiceInstance.ConsumedOperations | None
    ) = field(
        default=None,
        metadata={
            "name": "CONSUMED-OPERATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    local_unicast_addresses: (
        DdsCpConsumedServiceInstance.LocalUnicastAddresses | None
    ) = field(
        default=None,
        metadata={
            "name": "LOCAL-UNICAST-ADDRESSES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    minor_version: AnyVersionString | None = field(
        default=None,
        metadata={
            "name": "MINOR-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    required_service_instance_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "REQUIRED-SERVICE-INSTANCE-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    static_remote_multicast_addresses: (
        DdsCpConsumedServiceInstance.StaticRemoteMulticastAddresses | None
    ) = field(
        default=None,
        metadata={
            "name": "STATIC-REMOTE-MULTICAST-ADDRESSES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    static_remote_unicast_addresses: (
        DdsCpConsumedServiceInstance.StaticRemoteUnicastAddresses | None
    ) = field(
        default=None,
        metadata={
            "name": "STATIC-REMOTE-UNICAST-ADDRESSES",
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

    @dataclass(kw_only=True)
    class CapabilityRecords:
        tag_with_optional_value: list[TagWithOptionalValue] = field(
            default_factory=list,
            metadata={
                "name": "TAG-WITH-OPTIONAL-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class MethodActivationRoutingGroups:
        pdu_activation_routing_group: list[PduActivationRoutingGroup] = field(
            default_factory=list,
            metadata={
                "name": "PDU-ACTIVATION-ROUTING-GROUP",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class RoutingGroupRefs:
        routing_group_ref: list[
            DdsCpConsumedServiceInstance.RoutingGroupRefs.RoutingGroupRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "ROUTING-GROUP-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class RoutingGroupRef(Ref):
            dest: SoAdRoutingGroupSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class DdsFieldReplyTopicRef(Ref):
        dest: DdsCpTopicSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class DdsFieldRequestTopicRef(Ref):
        dest: DdsCpTopicSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class DdsMethodReplyTopicRef(Ref):
        dest: DdsCpTopicSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class DdsMethodRequestTopicRef(Ref):
        dest: DdsCpTopicSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class DdsServiceQosProfileRef(Ref):
        dest: DdsCpQosProfileSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ConsumedDdsOperations:
        dds_cp_service_instance_operation: list[
            DdsCpServiceInstanceOperation
        ] = field(
            default_factory=list,
            metadata={
                "name": "DDS-CP-SERVICE-INSTANCE-OPERATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ConsumedDdsServiceEvents:
        dds_cp_service_instance_event: list[DdsCpServiceInstanceEvent] = field(
            default_factory=list,
            metadata={
                "name": "DDS-CP-SERVICE-INSTANCE-EVENT",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ConsumedEvents:
        dds_service_instance_event_cp: list[DdsServiceInstanceEventCp] = field(
            default_factory=list,
            metadata={
                "name": "DDS-SERVICE-INSTANCE-EVENT-CP",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ConsumedFields:
        dds_service_instance_field_cp: list[DdsServiceInstanceFieldCp] = field(
            default_factory=list,
            metadata={
                "name": "DDS-SERVICE-INSTANCE-FIELD-CP",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ConsumedOperations:
        dds_service_instance_operation_cp: list[
            DdsServiceInstanceOperationCp
        ] = field(
            default_factory=list,
            metadata={
                "name": "DDS-SERVICE-INSTANCE-OPERATION-CP",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class LocalUnicastAddresses:
        application_endpoint_ref_conditional: list[
            ApplicationEndpointRefConditional
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-ENDPOINT-REF-CONDITIONAL",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class StaticRemoteMulticastAddresses:
        application_endpoint_ref_conditional: list[
            ApplicationEndpointRefConditional
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-ENDPOINT-REF-CONDITIONAL",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class StaticRemoteUnicastAddresses:
        application_endpoint_ref_conditional: list[
            ApplicationEndpointRefConditional
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-ENDPOINT-REF-CONDITIONAL",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

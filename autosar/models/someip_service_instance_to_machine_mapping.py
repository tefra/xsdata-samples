from __future__ import annotations

from dataclasses import dataclass, field

from .adaptive_platform_service_instance_subtypes_enum import (
    AdaptivePlatformServiceInstanceSubtypesEnum,
)
from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .ap_application_endpoint_subtypes_enum import (
    ApApplicationEndpointSubtypesEnum,
)
from .category_string import CategoryString
from .communication_connector_subtypes_enum import (
    CommunicationConnectorSubtypesEnum,
)
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .sec_oc_secure_com_props_subtypes_enum import (
    SecOcSecureComPropsSubtypesEnum,
)
from .secure_com_props_subtypes_enum import SecureComPropsSubtypesEnum
from .short_name_fragment import ShortNameFragment
from .someip_remote_multicast_config_subtypes_enum import (
    SomeipRemoteMulticastConfigSubtypesEnum,
)
from .someip_remote_unicast_config_subtypes_enum import (
    SomeipRemoteUnicastConfigSubtypesEnum,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SomeipServiceInstanceToMachineMapping:
    """
    This meta-class allows to map SomeipServiceInstances to a
    CommunicationConnector of a Machine.

    In this step the network configuration (IP Address, Transport Protocol,
    Port Number) for the ServiceInstance is defined.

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
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for: ARPackage.element Not
        Applicable for:
        DiagnosticMasterToSlaveEventMappingSet.masterToSlaveEventMapping
        Not Applicable for: FlexrayArTpChannel.pduPool
    :ivar communication_connector_ref: Reference to the Machine to which
        the ServiceInstance is mapped.
    :ivar sec_oc_com_props_for_multicast_refs: Reference to
        communication security configuration settings that are valid for
        the udp multicast endpoint (Port + Multicast IP Address) defined
        by the ServiceInstanceToMachineMapping.
    :ivar secure_com_props_for_tcp_ref: Reference to communication
        security configuration settings that are valid for the tcp
        unicast endpoint (Tcp Port + Unicast IP Address) defined by the
        ServiceInstanceToMachineMapping.
    :ivar secure_com_props_for_udp_ref: Reference to communication
        security configuration settings that are valid for the udp
        unicast endpoint (Udp Port + Unicast IP Address) defined by the
        ServiceInstanceToMachineMapping.
    :ivar service_instance_refs: Reference to a ServiceInstance that is
        mapped to the Machine.
    :ivar remote_multicast_config_refs: This reference defines a remote
        multicast Address (IP Address, Port) that is used in a static
        configuration to setup the communication path between a service
        provider and service consumer. This reference shall ONLY be used
        if the remote address is determined from the configuration and
        not at runtime from the Service Discovery.
    :ivar remote_unicast_config_refs: In case that a static service
        connection is used and a single peer exists this element is used
        to statically configure the remote peer's address.
    :ivar tcp_port_ref: local TcpPort that will be used by the
        ServiceInstance for the communication.
    :ivar udp_collection_buffer_size_threshold: Specifies the amount of
        data in bytes that shall be buffered for data transmission over
        the udp connection specified by this
        SomeipServiceInstanceToMachineMapping. If this attribute is set
        to a value, then the data collection feature is enabled.
    :ivar udp_port_ref: local UdpPort that will be used by the
        ServiceInstance for the communication.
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
        name = "SOMEIP-SERVICE-INSTANCE-TO-MACHINE-MAPPING"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        SomeipServiceInstanceToMachineMapping.ShortNameFragments | None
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
    annotations: SomeipServiceInstanceToMachineMapping.Annotations | None = (
        field(
            default=None,
            metadata={
                "name": "ANNOTATIONS",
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
    communication_connector_ref: (
        SomeipServiceInstanceToMachineMapping.CommunicationConnectorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "COMMUNICATION-CONNECTOR-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sec_oc_com_props_for_multicast_refs: (
        SomeipServiceInstanceToMachineMapping.SecOcComPropsForMulticastRefs
        | None
    ) = field(
        default=None,
        metadata={
            "name": "SEC-OC-COM-PROPS-FOR-MULTICAST-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    secure_com_props_for_tcp_ref: (
        SomeipServiceInstanceToMachineMapping.SecureComPropsForTcpRef | None
    ) = field(
        default=None,
        metadata={
            "name": "SECURE-COM-PROPS-FOR-TCP-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    secure_com_props_for_udp_ref: (
        SomeipServiceInstanceToMachineMapping.SecureComPropsForUdpRef | None
    ) = field(
        default=None,
        metadata={
            "name": "SECURE-COM-PROPS-FOR-UDP-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    service_instance_refs: (
        SomeipServiceInstanceToMachineMapping.ServiceInstanceRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "SERVICE-INSTANCE-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    remote_multicast_config_refs: (
        SomeipServiceInstanceToMachineMapping.RemoteMulticastConfigRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "REMOTE-MULTICAST-CONFIG-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    remote_unicast_config_refs: (
        SomeipServiceInstanceToMachineMapping.RemoteUnicastConfigRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "REMOTE-UNICAST-CONFIG-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tcp_port_ref: SomeipServiceInstanceToMachineMapping.TcpPortRef | None = (
        field(
            default=None,
            metadata={
                "name": "TCP-PORT-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    udp_collection_buffer_size_threshold: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "UDP-COLLECTION-BUFFER-SIZE-THRESHOLD",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    udp_port_ref: SomeipServiceInstanceToMachineMapping.UdpPortRef | None = (
        field(
            default=None,
            metadata={
                "name": "UDP-PORT-REF",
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
    class CommunicationConnectorRef(Ref):
        dest: CommunicationConnectorSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SecOcComPropsForMulticastRefs:
        sec_oc_com_props_for_multicast_ref: list[
            SomeipServiceInstanceToMachineMapping.SecOcComPropsForMulticastRefs.SecOcComPropsForMulticastRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "SEC-OC-COM-PROPS-FOR-MULTICAST-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class SecOcComPropsForMulticastRef(Ref):
            dest: SecOcSecureComPropsSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class SecureComPropsForTcpRef(Ref):
        dest: SecureComPropsSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SecureComPropsForUdpRef(Ref):
        dest: SecureComPropsSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ServiceInstanceRefs:
        service_instance_ref: list[
            SomeipServiceInstanceToMachineMapping.ServiceInstanceRefs.ServiceInstanceRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "SERVICE-INSTANCE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class ServiceInstanceRef(Ref):
            dest: AdaptivePlatformServiceInstanceSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class RemoteMulticastConfigRefs:
        remote_multicast_config_ref: list[
            SomeipServiceInstanceToMachineMapping.RemoteMulticastConfigRefs.RemoteMulticastConfigRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "REMOTE-MULTICAST-CONFIG-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class RemoteMulticastConfigRef(Ref):
            dest: SomeipRemoteMulticastConfigSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class RemoteUnicastConfigRefs:
        remote_unicast_config_ref: list[
            SomeipServiceInstanceToMachineMapping.RemoteUnicastConfigRefs.RemoteUnicastConfigRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "REMOTE-UNICAST-CONFIG-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class RemoteUnicastConfigRef(Ref):
            dest: SomeipRemoteUnicastConfigSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class TcpPortRef(Ref):
        dest: ApApplicationEndpointSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class UdpPortRef(Ref):
        dest: ApApplicationEndpointSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

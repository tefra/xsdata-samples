from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .boolean import Boolean
from .category_string import CategoryString
from .do_ip_eid_retrieval_enum import DoIpEidRetrievalEnum
from .generic_tp_connection_subtypes_enum import (
    GenericTpConnectionSubtypesEnum,
)
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .platform_module_ethernet_endpoint_configuration_subtypes_enum import (
    PlatformModuleEthernetEndpointConfigurationSubtypesEnum,
)
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .time_value import TimeValue
from .tls_certificate_availability_enum import TlsCertificateAvailabilityEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DoIpNetworkConfigurationDesign:
    """
    This element collects DoIP properties that are network interface
    specific.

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
    :ivar eid_retrieval: This attribute defines how DoIp Entitiy
        Identification is retrieved.
    :ivar is_activation_line_dependent: This attribute defines whether
        the network interface

        * is started "on-demand" when an activation line is sensed or
        * is always available.
    :ivar max_initial_vehicle_announcement_time: Upper bound for the
        time to wait in [s] for sending first vehicle announcement
        message after IP address assignment. Represents parameter
        A_DoIP_Announce_Wait of ISO 13400-2:2019. The value of this
        timing shall be determined randomly in the closed interval
        [0..maxInitialVehicleAnnouncementTime].
    :ivar max_tester_connections: Maximum amount of tester connections
        that shall be maintained at one time before alive check is
        performed.
    :ivar network_configuration_refs: Network configuration (Protocol,
        Port, IP Address) for transmission of DoIP messages on a
        specific VLAN.
    :ivar network_interface_id: This attribute defines the identifier
        for the DoIPInterface.
    :ivar tcp_alive_check_response_timeout: Timeout in [s] for waiting
        for a response to an Alive Check request before the connection
        is considered to be disconnected. Represents parameter
        T_TCP_AliveCheck of ISO 13400-2:2019.
    :ivar tcp_general_inactivity_time: Timeout in [s] for maximum
        inactivity of a TCP socket connection before the DoIP module
        will close the according socket connection. Represents parameter
        T_TCP_General_Inactivity of ISO 13400-2:2019.
    :ivar tcp_initial_inactivity_time: Timeout in [s] used for initial
        inactivity of a connected TCP socket connection directly after
        socket connection. Represents parameter T_TCP_Initial_Inactivity
        of ISO 13400-2:2019.
    :ivar tls_certificate_availability_behavior: Defines the DoIP
        behavior in case DoIP is configured to require always a TLS
        connection but no valid TLS certificate is present (available).
    :ivar tp_connection_refs: Reference to a TpConnection that
        identifies the receiver(s) of a particular communication
    :ivar vehicle_announcement_count: Number of vehicle announcement
        messages on IP address assignment. Represents parameter
        A_DoIP_Announce_Num of ISO 13400-2:2019.
    :ivar vehicle_announcement_interval: Time to wait in [s] for sending
        subsequent vehicle announcement messages. Represents parameter
        A_DoIP_Announce_Interval of ISO 13400-2:2019.
    :ivar vehicle_identification_sync_status: Defines if the optional
        VIN/GID synchronization status is used additionally in the
        vehicle identification/announcement.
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
        name = "DO-IP-NETWORK-CONFIGURATION-DESIGN"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        DoIpNetworkConfigurationDesign.ShortNameFragments | None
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
    annotations: DoIpNetworkConfigurationDesign.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    eid_retrieval: DoIpEidRetrievalEnum | None = field(
        default=None,
        metadata={
            "name": "EID-RETRIEVAL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    is_activation_line_dependent: Boolean | None = field(
        default=None,
        metadata={
            "name": "IS-ACTIVATION-LINE-DEPENDENT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_initial_vehicle_announcement_time: TimeValue | None = field(
        default=None,
        metadata={
            "name": "MAX-INITIAL-VEHICLE-ANNOUNCEMENT-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_tester_connections: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-TESTER-CONNECTIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_configuration_refs: (
        DoIpNetworkConfigurationDesign.NetworkConfigurationRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "NETWORK-CONFIGURATION-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_interface_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "NETWORK-INTERFACE-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tcp_alive_check_response_timeout: TimeValue | None = field(
        default=None,
        metadata={
            "name": "TCP-ALIVE-CHECK-RESPONSE-TIMEOUT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tcp_general_inactivity_time: TimeValue | None = field(
        default=None,
        metadata={
            "name": "TCP-GENERAL-INACTIVITY-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tcp_initial_inactivity_time: TimeValue | None = field(
        default=None,
        metadata={
            "name": "TCP-INITIAL-INACTIVITY-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tls_certificate_availability_behavior: (
        TlsCertificateAvailabilityEnum | None
    ) = field(
        default=None,
        metadata={
            "name": "TLS-CERTIFICATE-AVAILABILITY-BEHAVIOR",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tp_connection_refs: (
        DoIpNetworkConfigurationDesign.TpConnectionRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "TP-CONNECTION-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vehicle_announcement_count: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "VEHICLE-ANNOUNCEMENT-COUNT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vehicle_announcement_interval: TimeValue | None = field(
        default=None,
        metadata={
            "name": "VEHICLE-ANNOUNCEMENT-INTERVAL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vehicle_identification_sync_status: Boolean | None = field(
        default=None,
        metadata={
            "name": "VEHICLE-IDENTIFICATION-SYNC-STATUS",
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
    class NetworkConfigurationRefs:
        network_configuration_ref: list[
            DoIpNetworkConfigurationDesign.NetworkConfigurationRefs.NetworkConfigurationRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "NETWORK-CONFIGURATION-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class NetworkConfigurationRef(Ref):
            dest: PlatformModuleEthernetEndpointConfigurationSubtypesEnum = (
                field(
                    metadata={
                        "name": "DEST",
                        "type": "Attribute",
                    }
                )
            )

    @dataclass(kw_only=True)
    class TpConnectionRefs:
        tp_connection_ref: list[
            DoIpNetworkConfigurationDesign.TpConnectionRefs.TpConnectionRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "TP-CONNECTION-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class TpConnectionRef(Ref):
            dest: GenericTpConnectionSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

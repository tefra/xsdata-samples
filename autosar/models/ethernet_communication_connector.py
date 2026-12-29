from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .ap_application_endpoint import ApApplicationEndpoint
from .boolean import Boolean
from .can_xl_props_subtypes_enum import CanXlPropsSubtypesEnum
from .category_string import CategoryString
from .communication_controller_subtypes_enum import (
    CommunicationControllerSubtypesEnum,
)
from .eth_ip_props_subtypes_enum import EthIpPropsSubtypesEnum
from .frame_port import FramePort
from .i_pdu_port import IPduPort
from .i_signal_port import ISignalPort
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .network_endpoint_subtypes_enum import NetworkEndpointSubtypesEnum
from .nm_variant_enum import NmVariantEnum
from .physical_channel_ref_conditional import PhysicalChannelRefConditional
from .pnc_gateway_type_enum import PncGatewayTypeEnum
from .pnc_mapping_ident_ref_conditional import PncMappingIdentRefConditional
from .positive_integer import PositiveInteger
from .positive_unlimited_integer import PositiveUnlimitedInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class EthernetCommunicationConnector:
    """
    Ethernet specific attributes to the CommunicationConnector.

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
    :ivar comm_controller_ref: Reference to the communication
        controller. The CommunicationConnector and referenced
        CommunicationController shall be aggregated by the same
        ECUInstance.

        The communicationController can be referenced by several
        CommunicationConnector elements. This is important for the
        FlexRay Bus. FlexRay communicates via two physical channels. But
        only one controller in an ECU is responsible for both channels.
        Thus, two connectors (for channel A and for channel B) shall
        reference to the same controller.
    :ivar create_ecu_wakeup_source: If this parameter is available and
        set to true then a channel wakeup source shall be created for
        the PhysicalChannel referencing this CommunicationConnector.
    :ivar dynamic_pnc_to_channel_mapping_enabled: Defines if this
        EcuInstance shall implement the dynamic PNC-to-channel-mapping
        functionality on this CommunicationConnector and its respective
        PhysicalChannel.
    :ivar ecu_comm_port_instances: An ECUs reception or send ports.

        atpVariation: If signals/PDUs/frames are variable, the
        corresponding ports shall be variable, too.
    :ivar explicit_wakeup_channels: Defines a restriction which
        PhysicalChannels shall be woken up if this
        CommunicationConnector is the wakeup source. If not defined,
        then no restriction applies. This property was modified due to
        atpVariation (DirectedAssociationPattern).
    :ivar explicit_wakeup_pncs: Defines a restriction which PNCs shall
        be woken up if this CommunicationConnector is the wakeup source.
        If not defined, then no restriction applies. This property was
        modified due to atpVariation (DirectedAssociationPattern).
    :ivar nm_variant: Defines the functionality of Network Management.
    :ivar pnc_filter_array_masks: Bit mask for NM-Pdu Payload used to
        configure the NM filter mask for the Network Management.
    :ivar pnc_gateway_type: Defines if this EcuInstance shall implement
        the PncGateway functionality on this CommunicationConnector and
        its respective PhysicalChannel. Several EcuInstances on the same
        PhysicalChannel can have the PncGateway functionality enabled,
        but only one of them shall have the pncGatewayType "active".
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for: EcuInstance.connector
        Not Applicable for: MachineDesign.communicationConnector
    :ivar ap_application_endpoints: Collection of Application Addresses
        that are used on the CommunicationConnector.
    :ivar can_xl_props_refs: If the Ethernet frames handled by this
        EthernetCommunicationConnector are tunneled through CAN XL, then
        this reference shall refer the CanXlProps which contains the
        specific configuration parameters of the CAN XL controller of
        the physical CAN XL connection to be used for tunneling.
    :ivar eth_ip_props_ref: EcuInstance specific IP attributes.
    :ivar ip_v_6_path_mtu_enabled: If enabled the IPv6 processes
        incoming ICMPv6 "Packet Too Big" messages and stores a MTU value
        for each destination address.
    :ivar ip_v_6_path_mtu_timeout: If this value is >0 the IpV6 will
        reset the MTU value stored for each destination after n seconds.
    :ivar maximum_transmission_unit: This attribute specifies the
        maximum transmission unit in bytes.
    :ivar neighbor_cache_size: This attribute specifies the size of
        neighbor cache or ARP table in units of entries.
    :ivar network_endpoint_refs: NetworkEndpoints
    :ivar path_mtu_enabled: If enabled the IPv4/IPv6 processes incoming
        ICMP "Packet Too Big" messages and stores a MTU value for each
        destination address.
    :ivar path_mtu_timeout: If this value is >0 the IPv4/IPv6 will reset
        the MTU value stored for each destination after n seconds.
    :ivar pnc_filter_data_mask: Bit mask for Ethernet Payload used to
        configure the NM filter mask for the Network Management.
    :ivar unicast_network_endpoint_refs: Network Endpoint that defines
        the IPAddress of the machine.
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
        name = "ETHERNET-COMMUNICATION-CONNECTOR"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        EthernetCommunicationConnector.ShortNameFragments | None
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
    annotations: EthernetCommunicationConnector.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    comm_controller_ref: (
        EthernetCommunicationConnector.CommControllerRef | None
    ) = field(
        default=None,
        metadata={
            "name": "COMM-CONTROLLER-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    create_ecu_wakeup_source: Boolean | None = field(
        default=None,
        metadata={
            "name": "CREATE-ECU-WAKEUP-SOURCE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dynamic_pnc_to_channel_mapping_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ecu_comm_port_instances: (
        EthernetCommunicationConnector.EcuCommPortInstances | None
    ) = field(
        default=None,
        metadata={
            "name": "ECU-COMM-PORT-INSTANCES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    explicit_wakeup_channels: (
        EthernetCommunicationConnector.ExplicitWakeupChannels | None
    ) = field(
        default=None,
        metadata={
            "name": "EXPLICIT-WAKEUP-CHANNELS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    explicit_wakeup_pncs: (
        EthernetCommunicationConnector.ExplicitWakeupPncs | None
    ) = field(
        default=None,
        metadata={
            "name": "EXPLICIT-WAKEUP-PNCS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    nm_variant: NmVariantEnum | None = field(
        default=None,
        metadata={
            "name": "NM-VARIANT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pnc_filter_array_masks: (
        EthernetCommunicationConnector.PncFilterArrayMasks | None
    ) = field(
        default=None,
        metadata={
            "name": "PNC-FILTER-ARRAY-MASKS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pnc_gateway_type: PncGatewayTypeEnum | None = field(
        default=None,
        metadata={
            "name": "PNC-GATEWAY-TYPE",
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
    ap_application_endpoints: (
        EthernetCommunicationConnector.ApApplicationEndpoints | None
    ) = field(
        default=None,
        metadata={
            "name": "AP-APPLICATION-ENDPOINTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    can_xl_props_refs: EthernetCommunicationConnector.CanXlPropsRefs | None = (
        field(
            default=None,
            metadata={
                "name": "CAN-XL-PROPS-REFS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    eth_ip_props_ref: EthernetCommunicationConnector.EthIpPropsRef | None = (
        field(
            default=None,
            metadata={
                "name": "ETH-IP-PROPS-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    ip_v_6_path_mtu_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "IP-V-6-PATH-MTU-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ip_v_6_path_mtu_timeout: TimeValue | None = field(
        default=None,
        metadata={
            "name": "IP-V-6-PATH-MTU-TIMEOUT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    maximum_transmission_unit: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAXIMUM-TRANSMISSION-UNIT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    neighbor_cache_size: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "NEIGHBOR-CACHE-SIZE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_endpoint_refs: (
        EthernetCommunicationConnector.NetworkEndpointRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "NETWORK-ENDPOINT-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    path_mtu_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "PATH-MTU-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    path_mtu_timeout: TimeValue | None = field(
        default=None,
        metadata={
            "name": "PATH-MTU-TIMEOUT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pnc_filter_data_mask: PositiveUnlimitedInteger | None = field(
        default=None,
        metadata={
            "name": "PNC-FILTER-DATA-MASK",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    unicast_network_endpoint_refs: (
        EthernetCommunicationConnector.UnicastNetworkEndpointRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "UNICAST-NETWORK-ENDPOINT-REFS",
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
    class CommControllerRef(Ref):
        dest: CommunicationControllerSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class EcuCommPortInstances:
        frame_port_or_i_pdu_port_or_i_signal_port: list[
            FramePort | IPduPort | ISignalPort
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "FRAME-PORT",
                        "type": FramePort,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "I-PDU-PORT",
                        "type": IPduPort,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "I-SIGNAL-PORT",
                        "type": ISignalPort,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class ExplicitWakeupChannels:
        physical_channel_ref_conditional: list[
            PhysicalChannelRefConditional
        ] = field(
            default_factory=list,
            metadata={
                "name": "PHYSICAL-CHANNEL-REF-CONDITIONAL",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ExplicitWakeupPncs:
        pnc_mapping_ident_ref_conditional: list[
            PncMappingIdentRefConditional
        ] = field(
            default_factory=list,
            metadata={
                "name": "PNC-MAPPING-IDENT-REF-CONDITIONAL",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class PncFilterArrayMasks:
        pnc_filter_array_mask: list[PositiveInteger] = field(
            default_factory=list,
            metadata={
                "name": "PNC-FILTER-ARRAY-MASK",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ApApplicationEndpoints:
        ap_application_endpoint: list[ApApplicationEndpoint] = field(
            default_factory=list,
            metadata={
                "name": "AP-APPLICATION-ENDPOINT",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class CanXlPropsRefs:
        can_xl_props_ref: list[
            EthernetCommunicationConnector.CanXlPropsRefs.CanXlPropsRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "CAN-XL-PROPS-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class CanXlPropsRef(Ref):
            dest: CanXlPropsSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class EthIpPropsRef(Ref):
        dest: EthIpPropsSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class NetworkEndpointRefs:
        network_endpoint_ref: list[
            EthernetCommunicationConnector.NetworkEndpointRefs.NetworkEndpointRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "NETWORK-ENDPOINT-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class NetworkEndpointRef(Ref):
            dest: NetworkEndpointSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class UnicastNetworkEndpointRefs:
        unicast_network_endpoint_ref: list[
            EthernetCommunicationConnector.UnicastNetworkEndpointRefs.UnicastNetworkEndpointRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "UNICAST-NETWORK-ENDPOINT-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class UnicastNetworkEndpointRef(Ref):
            dest: NetworkEndpointSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

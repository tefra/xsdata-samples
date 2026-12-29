from __future__ import annotations

from dataclasses import dataclass, field

from .access_control_enum import AccessControlEnum
from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .can_communication_connector import CanCommunicationConnector
from .can_communication_controller import CanCommunicationController
from .category_string import CategoryString
from .client_id_range import ClientIdRange
from .crypto_key_slot_design import CryptoKeySlotDesign
from .do_ip_functional_cluster_design import DoIpFunctionalClusterDesign
from .eth_ip_props_subtypes_enum import EthIpPropsSubtypesEnum
from .eth_tcp_ip_icmp_props_subtypes_enum import EthTcpIpIcmpPropsSubtypesEnum
from .eth_tcp_ip_props_subtypes_enum import EthTcpIpPropsSubtypesEnum
from .ethernet_communication_connector import EthernetCommunicationConnector
from .ethernet_communication_controller import EthernetCommunicationController
from .flexray_communication_connector import FlexrayCommunicationConnector
from .flexray_communication_controller import FlexrayCommunicationController
from .identifier import Identifier
from .ids_functional_cluster_design import IdsFunctionalClusterDesign
from .lin_communication_connector import LinCommunicationConnector
from .lin_master import LinMaster
from .lin_slave import LinSlave
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .processor import Processor
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .someip_service_discovery import SomeipServiceDiscovery
from .sovd_gateway_design import SovdGatewayDesign
from .sovd_server_design import SovdServerDesign
from .time_value import TimeValue
from .ttcan_communication_connector import TtcanCommunicationConnector
from .ttcan_communication_controller import TtcanCommunicationController
from .user_defined_communication_connector import (
    UserDefinedCommunicationConnector,
)
from .user_defined_communication_controller import (
    UserDefinedCommunicationController,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class MachineDesign:
    """
    This meta-class represents the ability to define requirements on a
    Machine in the context of designing a system.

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
    :ivar access_control: This attribute defines how the access
        restriction to the Service Instance is defined.
    :ivar client_id_range: Optional restriction of Client Identifiers
        for this Machine to an allowed range of numerical values.
    :ivar communication_connectors: This aggregation defines the network
        connection of the machine. This aggregation contains a variation
        point although it is not variant. Therefore, this variation
        point shall not exist in models. See constr_2638.
    :ivar communication_controllers: CommunicationControllers of the
        Machine that are used for description of 10-Base-T1S topologies
        This aggregation contains a variation point although it is not
        variant. Therefore, this variation point shall not exist in
        models. See constr_2638.
    :ivar crypto_key_slots: This aggregation represents the key slots
        for which a key slot design is created in the context of the
        enclosing machine design.
    :ivar eth_ip_props_refs: Machine specific IP attributes.
    :ivar functional_cluster_designs: Configuration settings for
        Functional Clusters on the machine design level.
    :ivar pn_reset_timer: Specifies the runtime of the reset timer in
        seconds. This reset time is valid for the reset of PN requests.
    :ivar pnc_prepare_sleep_timer: Time in seconds the PNC state machine
        shall wait in PNC_PREPARE_SLEEP.
    :ivar processors: This represents the collection of processors owned
        by the enclosing MachineDesign.
    :ivar service_discovery_configs: Set of service discovery
        configuration settings that are defined on the machine for
        individual CommunicationConnectors.
    :ivar tcp_ip_icmp_props_refs: Machine specific ICMP (Internet
        Control Message Protocol) attributes
    :ivar tcp_ip_props_refs: Machine specific TcpIp Stack attributes.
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
        name = "MACHINE-DESIGN"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: MachineDesign.ShortNameFragments | None = field(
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
    annotations: MachineDesign.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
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
    access_control: AccessControlEnum | None = field(
        default=None,
        metadata={
            "name": "ACCESS-CONTROL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    client_id_range: ClientIdRange | None = field(
        default=None,
        metadata={
            "name": "CLIENT-ID-RANGE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    communication_connectors: MachineDesign.CommunicationConnectors | None = (
        field(
            default=None,
            metadata={
                "name": "COMMUNICATION-CONNECTORS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    communication_controllers: (
        MachineDesign.CommunicationControllers | None
    ) = field(
        default=None,
        metadata={
            "name": "COMMUNICATION-CONTROLLERS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    crypto_key_slots: MachineDesign.CryptoKeySlots | None = field(
        default=None,
        metadata={
            "name": "CRYPTO-KEY-SLOTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    eth_ip_props_refs: MachineDesign.EthIpPropsRefs | None = field(
        default=None,
        metadata={
            "name": "ETH-IP-PROPS-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    functional_cluster_designs: (
        MachineDesign.FunctionalClusterDesigns | None
    ) = field(
        default=None,
        metadata={
            "name": "FUNCTIONAL-CLUSTER-DESIGNS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pn_reset_timer: TimeValue | None = field(
        default=None,
        metadata={
            "name": "PN-RESET-TIMER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pnc_prepare_sleep_timer: TimeValue | None = field(
        default=None,
        metadata={
            "name": "PNC-PREPARE-SLEEP-TIMER",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    processors: MachineDesign.Processors | None = field(
        default=None,
        metadata={
            "name": "PROCESSORS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    service_discovery_configs: MachineDesign.ServiceDiscoveryConfigs | None = (
        field(
            default=None,
            metadata={
                "name": "SERVICE-DISCOVERY-CONFIGS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    tcp_ip_icmp_props_refs: MachineDesign.TcpIpIcmpPropsRefs | None = field(
        default=None,
        metadata={
            "name": "TCP-IP-ICMP-PROPS-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tcp_ip_props_refs: MachineDesign.TcpIpPropsRefs | None = field(
        default=None,
        metadata={
            "name": "TCP-IP-PROPS-REFS",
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
    class CommunicationConnectors:
        choice: list[
            CanCommunicationConnector
            | EthernetCommunicationConnector
            | FlexrayCommunicationConnector
            | LinCommunicationConnector
            | TtcanCommunicationConnector
            | UserDefinedCommunicationConnector
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "CAN-COMMUNICATION-CONNECTOR",
                        "type": CanCommunicationConnector,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETHERNET-COMMUNICATION-CONNECTOR",
                        "type": EthernetCommunicationConnector,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FLEXRAY-COMMUNICATION-CONNECTOR",
                        "type": FlexrayCommunicationConnector,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIN-COMMUNICATION-CONNECTOR",
                        "type": LinCommunicationConnector,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TTCAN-COMMUNICATION-CONNECTOR",
                        "type": TtcanCommunicationConnector,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "USER-DEFINED-COMMUNICATION-CONNECTOR",
                        "type": UserDefinedCommunicationConnector,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class CommunicationControllers:
        choice: list[
            CanCommunicationController
            | EthernetCommunicationController
            | FlexrayCommunicationController
            | LinMaster
            | LinSlave
            | TtcanCommunicationController
            | UserDefinedCommunicationController
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "CAN-COMMUNICATION-CONTROLLER",
                        "type": CanCommunicationController,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETHERNET-COMMUNICATION-CONTROLLER",
                        "type": EthernetCommunicationController,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FLEXRAY-COMMUNICATION-CONTROLLER",
                        "type": FlexrayCommunicationController,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIN-MASTER",
                        "type": LinMaster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIN-SLAVE",
                        "type": LinSlave,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TTCAN-COMMUNICATION-CONTROLLER",
                        "type": TtcanCommunicationController,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "USER-DEFINED-COMMUNICATION-CONTROLLER",
                        "type": UserDefinedCommunicationController,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class CryptoKeySlots:
        crypto_key_slot_design: list[CryptoKeySlotDesign] = field(
            default_factory=list,
            metadata={
                "name": "CRYPTO-KEY-SLOT-DESIGN",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class EthIpPropsRefs:
        eth_ip_props_ref: list[MachineDesign.EthIpPropsRefs.EthIpPropsRef] = (
            field(
                default_factory=list,
                metadata={
                    "name": "ETH-IP-PROPS-REF",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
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
    class FunctionalClusterDesigns:
        choice: list[
            DoIpFunctionalClusterDesign
            | IdsFunctionalClusterDesign
            | SovdGatewayDesign
            | SovdServerDesign
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "DO-IP-FUNCTIONAL-CLUSTER-DESIGN",
                        "type": DoIpFunctionalClusterDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDS-FUNCTIONAL-CLUSTER-DESIGN",
                        "type": IdsFunctionalClusterDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOVD-GATEWAY-DESIGN",
                        "type": SovdGatewayDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOVD-SERVER-DESIGN",
                        "type": SovdServerDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class Processors:
        processor: list[Processor] = field(
            default_factory=list,
            metadata={
                "name": "PROCESSOR",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ServiceDiscoveryConfigs:
        someip_service_discovery: list[SomeipServiceDiscovery] = field(
            default_factory=list,
            metadata={
                "name": "SOMEIP-SERVICE-DISCOVERY",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class TcpIpIcmpPropsRefs:
        tcp_ip_icmp_props_ref: list[
            MachineDesign.TcpIpIcmpPropsRefs.TcpIpIcmpPropsRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "TCP-IP-ICMP-PROPS-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class TcpIpIcmpPropsRef(Ref):
            dest: EthTcpIpIcmpPropsSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class TcpIpPropsRefs:
        tcp_ip_props_ref: list[MachineDesign.TcpIpPropsRefs.TcpIpPropsRef] = (
            field(
                default_factory=list,
                metadata={
                    "name": "TCP-IP-PROPS-REF",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )

        @dataclass(kw_only=True)
        class TcpIpPropsRef(Ref):
            dest: EthTcpIpPropsSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

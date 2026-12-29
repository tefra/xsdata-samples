from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .category_string import CategoryString
from .data_link_layer_rule import DataLinkLayerRule
from .dds_rule import DdsRule
from .do_ip_rule import DoIpRule
from .identifier import Identifier
from .ipv_4_rule import Ipv4Rule
from .ipv_6_rule import Ipv6Rule
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .payload_byte_pattern_rule import PayloadBytePatternRule
from .positive_integer import PositiveInteger
from .short_name_fragment import ShortNameFragment
from .someip_protocol_rule import SomeipProtocolRule
from .someip_sd_rule import SomeipSdRule
from .tcp_rule import TcpRule
from .udp_rule import UdpRule

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class FirewallRule:
    """
    Firewall Rule that defines the control information in individual
    packets.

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
    :ivar bucket_size: This attribute defines the capacity of the queue
        for rate limitation (leaky-bucket Algorithm).
    :ivar data_link_layer_rule: Configuration of rules on the Data Link
        Layer
    :ivar dds_rule: Configuration of firewall rules for DDS.
    :ivar do_ip_rule: Configuration of firewall rules for DoIP messages
    :ivar network_layer_rule: Configuration of rules on the Network
        Layer
    :ivar payload_byte_pattern_rules: Configuration of generic firewall
        rules
    :ivar refill_amount: This attribute defines the output rate that
        describes how many packets leave the queue per second
        (leaky-bucket Algorithm).
    :ivar someip_rule: Configuration of firewall rules for SOME/IP
        messages
    :ivar someip_sd_rule: Configuration of firewall rules for SOME/IP
        Service Discovery messages
    :ivar transport_layer_rule: Configuration of rules on the Transport
        Layer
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
        name = "FIREWALL-RULE"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: FirewallRule.ShortNameFragments | None = field(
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
    annotations: FirewallRule.Annotations | None = field(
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
    bucket_size: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "BUCKET-SIZE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    data_link_layer_rule: DataLinkLayerRule | None = field(
        default=None,
        metadata={
            "name": "DATA-LINK-LAYER-RULE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dds_rule: DdsRule | None = field(
        default=None,
        metadata={
            "name": "DDS-RULE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    do_ip_rule: DoIpRule | None = field(
        default=None,
        metadata={
            "name": "DO-IP-RULE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_layer_rule: FirewallRule.NetworkLayerRule | None = field(
        default=None,
        metadata={
            "name": "NETWORK-LAYER-RULE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    payload_byte_pattern_rules: FirewallRule.PayloadBytePatternRules | None = (
        field(
            default=None,
            metadata={
                "name": "PAYLOAD-BYTE-PATTERN-RULES",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    refill_amount: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "REFILL-AMOUNT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    someip_rule: SomeipProtocolRule | None = field(
        default=None,
        metadata={
            "name": "SOMEIP-RULE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    someip_sd_rule: SomeipSdRule | None = field(
        default=None,
        metadata={
            "name": "SOMEIP-SD-RULE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transport_layer_rule: FirewallRule.TransportLayerRule | None = field(
        default=None,
        metadata={
            "name": "TRANSPORT-LAYER-RULE",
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
    class NetworkLayerRule:
        ipv_4_rule_or_ipv_6_rule: Ipv4Rule | Ipv6Rule | None = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "IPV-4-RULE",
                        "type": Ipv4Rule,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IPV-6-RULE",
                        "type": Ipv6Rule,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class PayloadBytePatternRules:
        payload_byte_pattern_rule: list[PayloadBytePatternRule] = field(
            default_factory=list,
            metadata={
                "name": "PAYLOAD-BYTE-PATTERN-RULE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class TransportLayerRule:
        tcp_rule_or_udp_rule: TcpRule | UdpRule | None = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "TCP-RULE",
                        "type": TcpRule,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "UDP-RULE",
                        "type": UdpRule,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

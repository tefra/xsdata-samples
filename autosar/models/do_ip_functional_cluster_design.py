from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .boolean import Boolean
from .category_string import CategoryString
from .do_ip_logical_address import DoIpLogicalAddress
from .do_ip_network_configuration_design import DoIpNetworkConfigurationDesign
from .do_ip_request_configuration_design import DoIpRequestConfigurationDesign
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .positive_unlimited_integer import PositiveUnlimitedInteger
from .short_name_fragment import ShortNameFragment

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DoIpFunctionalClusterDesign:
    """
    This meta-class defines the attributes for the DoIP configuration
    settings in the MachineDesign.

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
    :ivar do_ip_logical_address: This aggregation contains information
        about the DoIP logical address.
    :ivar do_ip_protocol_version: Configures the DoIP protocol version
        used in the generic DoIP header. The valid range of this
        parameter is defined by the always latest release of ISO 13400-2
        and can be extended with every new release of the ISO document.
        As example a value of 0x03 defines the ISO 13400-2:2019 release.
    :ivar eid: Configured EID (Entity ID) used for VehicleIdentification
        Request.
    :ivar entity_status_max_byte_field_use: This attribute is used to
        distinguish the optional support of the Max data size element of
        a diagnostic entity status response.
    :ivar max_request_bytes: Specifies the maximum allowed bytes of a
        DoIP message request without the DoIP header.
    :ivar network_interfaces: This element collects DoIP properties that
        are network interface specific.
    :ivar request_configuration_designs: Request configuration that is
        used to determine whether an incoming DiagnosticMessage request
        needs to be interpreted as PHYSICAL or FUNCTIONAL. Any request
        with target address not within the configured target address
        range will be rejected.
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
        name = "DO-IP-FUNCTIONAL-CLUSTER-DESIGN"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        DoIpFunctionalClusterDesign.ShortNameFragments | None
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
    annotations: DoIpFunctionalClusterDesign.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    do_ip_logical_address: DoIpLogicalAddress | None = field(
        default=None,
        metadata={
            "name": "DO-IP-LOGICAL-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    do_ip_protocol_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "DO-IP-PROTOCOL-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    eid: PositiveUnlimitedInteger | None = field(
        default=None,
        metadata={
            "name": "EID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    entity_status_max_byte_field_use: Boolean | None = field(
        default=None,
        metadata={
            "name": "ENTITY-STATUS-MAX-BYTE-FIELD-USE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_request_bytes: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-REQUEST-BYTES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_interfaces: (
        DoIpFunctionalClusterDesign.NetworkInterfaces | None
    ) = field(
        default=None,
        metadata={
            "name": "NETWORK-INTERFACES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    request_configuration_designs: (
        DoIpFunctionalClusterDesign.RequestConfigurationDesigns | None
    ) = field(
        default=None,
        metadata={
            "name": "REQUEST-CONFIGURATION-DESIGNS",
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
    class NetworkInterfaces:
        do_ip_network_configuration_design: list[
            DoIpNetworkConfigurationDesign
        ] = field(
            default_factory=list,
            metadata={
                "name": "DO-IP-NETWORK-CONFIGURATION-DESIGN",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class RequestConfigurationDesigns:
        do_ip_request_configuration_design: list[
            DoIpRequestConfigurationDesign
        ] = field(
            default_factory=list,
            metadata={
                "name": "DO-IP-REQUEST-CONFIGURATION-DESIGN",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

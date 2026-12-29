from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .category_string import CategoryString
from .diagnostic_contribution_set_subtypes_enum import (
    DiagnosticContributionSetSubtypesEnum,
)
from .diagnostic_external_authentication_identification import (
    DiagnosticExternalAuthenticationIdentification,
)
from .diagnostic_service_validation_configuration import (
    DiagnosticServiceValidationConfiguration,
)
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .software_cluster_doip_diagnostic_address import (
    SoftwareClusterDoipDiagnosticAddress,
)
from .software_cluster_sovd_address import SoftwareClusterSovdAddress
from .software_cluster_uds_diagnostic_address import (
    SoftwareClusterUdsDiagnosticAddress,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SoftwareClusterDiagnosticDeploymentProps:
    """
    This meta-class acts as the owner of all deployment-related diagnostic
    properties of a SoftwareCluster.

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
    :ivar diagnostic_addresss: This aggregation represents the
        collection of diagnostic addresses that apply for the
        SoftwareCluster.
    :ivar diagnostic_extract_ref: This reference identifies the
        DiagnosticContributionSet that is applicable for the referencing
        SoftwareCluster.
    :ivar external_authentications: This aggregation supports the
        configuration of the authentication of diagnostic clients.
    :ivar max_conversations: Maximum number of diagnostic Conversations
        supported by the Diagnostic Server Instance. This attribute has
        no relation to the definition of the maximum number of clients
        in DoIP context, configured by means of
        DoIpNetworkConfiguration.maxTesterConnections.
    :ivar power_down_time: This attribute indicates the minimum time of
        the stand-by sequence the server will remain in the power-down
        sequence. The unit is seconds.
    :ivar validation_configuration: This aggregation represents the
        ability to define the order of manufacturer and supplier
        validations in diagnostic management.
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
        name = "SOFTWARE-CLUSTER-DIAGNOSTIC-DEPLOYMENT-PROPS"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        SoftwareClusterDiagnosticDeploymentProps.ShortNameFragments | None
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
    annotations: (
        SoftwareClusterDiagnosticDeploymentProps.Annotations | None
    ) = field(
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
    diagnostic_addresss: (
        SoftwareClusterDiagnosticDeploymentProps.DiagnosticAddresss | None
    ) = field(
        default=None,
        metadata={
            "name": "DIAGNOSTIC-ADDRESSS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    diagnostic_extract_ref: (
        SoftwareClusterDiagnosticDeploymentProps.DiagnosticExtractRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DIAGNOSTIC-EXTRACT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    external_authentications: (
        SoftwareClusterDiagnosticDeploymentProps.ExternalAuthentications | None
    ) = field(
        default=None,
        metadata={
            "name": "EXTERNAL-AUTHENTICATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_conversations: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-CONVERSATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    power_down_time: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "POWER-DOWN-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    validation_configuration: (
        DiagnosticServiceValidationConfiguration | None
    ) = field(
        default=None,
        metadata={
            "name": "VALIDATION-CONFIGURATION",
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
    class DiagnosticAddresss:
        software_cluster_doip_diagnostic_address_or_software_cluster_sovd_address_or_software_cluster_uds_diagnostic_address: list[
            SoftwareClusterDoipDiagnosticAddress
            | SoftwareClusterSovdAddress
            | SoftwareClusterUdsDiagnosticAddress
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "SOFTWARE-CLUSTER-DOIP-DIAGNOSTIC-ADDRESS",
                        "type": SoftwareClusterDoipDiagnosticAddress,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOFTWARE-CLUSTER-SOVD-ADDRESS",
                        "type": SoftwareClusterSovdAddress,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOFTWARE-CLUSTER-UDS-DIAGNOSTIC-ADDRESS",
                        "type": SoftwareClusterUdsDiagnosticAddress,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class DiagnosticExtractRef(Ref):
        dest: DiagnosticContributionSetSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ExternalAuthentications:
        diagnostic_external_authentication_identification: list[
            DiagnosticExternalAuthenticationIdentification
        ] = field(
            default_factory=list,
            metadata={
                "name": "DIAGNOSTIC-EXTERNAL-AUTHENTICATION-IDENTIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

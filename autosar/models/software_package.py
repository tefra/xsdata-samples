from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .artifact_locator import ArtifactLocator
from .category_string import CategoryString
from .crypto_service_certificate_subtypes_enum import (
    CryptoServiceCertificateSubtypesEnum,
)
from .documentation_subtypes_enum import DocumentationSubtypesEnum
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .revision_label_string import RevisionLabelString
from .short_name_fragment import ShortNameFragment
from .software_cluster_subtypes_enum import SoftwareClusterSubtypesEnum
from .software_package_action_type_enum import SoftwarePackageActionTypeEnum
from .software_package_activation_action_enum import (
    SoftwarePackageActivationActionEnum,
)
from .strong_revision_label_string import StrongRevisionLabelString
from .time_value import TimeValue
from .uri_description import UriDescription

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SoftwarePackage:
    """
    This meta-class represents the ability to formalize the content of a
    software package.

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
    :ivar action_type: This attribute defines the action to be taken in
        the step of processing the enclosing SoftwarePackage.
    :ivar activation_action: This attribute governs the action to be
        taken after the installation of the SoftwareCluster completed.
    :ivar artifact_locator: This attribute identifies the software
        package at configuration time, out of the context of an AUTOSAR
        model.
    :ivar compressed_software_package_size: This size represents the
        size of the compressed SoftwarePackage.
    :ivar delta_package_applicable_version: This attribute identifies
        the version of the included SoftwareCluster for which the
        enclosing SoftwarePackage can be used as a delta update
    :ivar estimated_duration_of_operation: This attribute provides an
        estimation about how long the operation of the SoftwarePackage
        is going to take for its transfer, processing and activation
        when updated standalone (not within an update campaign)
    :ivar minimum_supported_ucm_version: This attribute identifies the
        minimum supported version of the UCM for this SoftwarePackage.
    :ivar packager_id: This attribute identifies Id of the organization
        that provides the packager generating the SoftwarePackage.
    :ivar packager_signature_ref: This reference identifies the
        certificate that represents the packager's signature.
    :ivar primary_download_uri: This attribute represents the
        description of the primary download location.
    :ivar purpose_of_update_ref: The referenced Documentation is
        supposed to provide a description of the purpose of the update.
    :ivar secondary_download_uris: This attribute represents the
        description of the secondary download locations.
    :ivar software_cluster_ref: This reference identifies the
        SoftwareCluster that belongs to the SoftwarePackage. The nature
        of this relation is actually more like an aggregation than a
        reference. But the relation is still modelled as a reference
        because two ARElements cannot aggregate each other.
    :ivar uncompressed_software_cluster_size: This attribute gives an
        indication about the storage that has to be available on the
        target.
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
        name = "SOFTWARE-PACKAGE"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: SoftwarePackage.ShortNameFragments | None = field(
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
    annotations: SoftwarePackage.Annotations | None = field(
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
    action_type: SoftwarePackageActionTypeEnum | None = field(
        default=None,
        metadata={
            "name": "ACTION-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    activation_action: SoftwarePackageActivationActionEnum | None = field(
        default=None,
        metadata={
            "name": "ACTIVATION-ACTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    artifact_locator: ArtifactLocator | None = field(
        default=None,
        metadata={
            "name": "ARTIFACT-LOCATOR",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    compressed_software_package_size: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "COMPRESSED-SOFTWARE-PACKAGE-SIZE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    delta_package_applicable_version: StrongRevisionLabelString | None = field(
        default=None,
        metadata={
            "name": "DELTA-PACKAGE-APPLICABLE-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    estimated_duration_of_operation: TimeValue | None = field(
        default=None,
        metadata={
            "name": "ESTIMATED-DURATION-OF-OPERATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    minimum_supported_ucm_version: RevisionLabelString | None = field(
        default=None,
        metadata={
            "name": "MINIMUM-SUPPORTED-UCM-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    packager_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PACKAGER-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    packager_signature_ref: SoftwarePackage.PackagerSignatureRef | None = (
        field(
            default=None,
            metadata={
                "name": "PACKAGER-SIGNATURE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    primary_download_uri: UriDescription | None = field(
        default=None,
        metadata={
            "name": "PRIMARY-DOWNLOAD-URI",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    purpose_of_update_ref: SoftwarePackage.PurposeOfUpdateRef | None = field(
        default=None,
        metadata={
            "name": "PURPOSE-OF-UPDATE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    secondary_download_uris: SoftwarePackage.SecondaryDownloadUris | None = (
        field(
            default=None,
            metadata={
                "name": "SECONDARY-DOWNLOAD-URIS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    software_cluster_ref: SoftwarePackage.SoftwareClusterRef | None = field(
        default=None,
        metadata={
            "name": "SOFTWARE-CLUSTER-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    uncompressed_software_cluster_size: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "UNCOMPRESSED-SOFTWARE-CLUSTER-SIZE",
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
    class PackagerSignatureRef(Ref):
        dest: CryptoServiceCertificateSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class PurposeOfUpdateRef(Ref):
        dest: DocumentationSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SecondaryDownloadUris:
        uri_description: list[UriDescription] = field(
            default_factory=list,
            metadata={
                "name": "URI-DESCRIPTION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SoftwareClusterRef(Ref):
        dest: SoftwareClusterSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .category_string import CategoryString
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .persistency_collection_level_update_strategy_enum import (
    PersistencyCollectionLevelUpdateStrategyEnum,
)
from .persistency_delete_strategy_enum import PersistencyDeleteStrategyEnum
from .persistency_deployment_uri import PersistencyDeploymentUri
from .persistency_file import PersistencyFile
from .persistency_redundancy_crc import PersistencyRedundancyCrc
from .persistency_redundancy_hash import PersistencyRedundancyHash
from .persistency_redundancy_m_out_of_n import PersistencyRedundancyMOutOfN
from .positive_integer import PositiveInteger
from .positive_unlimited_integer import PositiveUnlimitedInteger
from .short_name_fragment import ShortNameFragment
from .strong_revision_label_string import StrongRevisionLabelString

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class PersistencyFileStorage:
    """
    This meta-class comes with the ability to define a collection of single
    files (directory) that creates the deployment-side counterpart to a
    PortPrototype typed by a PersistencyFileStorageInterface.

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
    :ivar deployment_uris: This aggregation represents the collection of
        URIs relevant for the enclosing PersistencyDeployment.
    :ivar maximum_allowed_size: The value of this attribute represents
        the maximum size (unit: bytes) allowed at target-configuration
        time for the enclosing PersistencyDeployment.
    :ivar minimum_sustained_size: The value of this attribute represents
        the minimum size (unit: bytes) guaranteed at deployment time for
        the enclosing PersistencyDeployment.
    :ivar redundancy_handlings: This aggregation represents the chosen
        approaches to handle redundancy.
    :ivar update_strategy: This attribute shall be used to specify the
        update strategy of the respective PersistencyDeployment as a
        whole.
    :ivar version: The attribute represents the version of the
        PersistencyFileStorage or PersistencyKeyValueStorage.
    :ivar delete_strategy: This attribute can be used to configure the
        reaction to the existence of too many files in the file storage
    :ivar files: This aggregation represents the collection of files
        aggregated by the PersistencyFileStorage.
    :ivar max_number_of_files: Upper bound for the number of files in
        this PersistencyFileStorage.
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
        name = "PERSISTENCY-FILE-STORAGE"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: PersistencyFileStorage.ShortNameFragments | None = (
        field(
            default=None,
            metadata={
                "name": "SHORT-NAME-FRAGMENTS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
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
    annotations: PersistencyFileStorage.Annotations | None = field(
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
    deployment_uris: PersistencyFileStorage.DeploymentUris | None = field(
        default=None,
        metadata={
            "name": "DEPLOYMENT-URIS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    maximum_allowed_size: PositiveUnlimitedInteger | None = field(
        default=None,
        metadata={
            "name": "MAXIMUM-ALLOWED-SIZE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    minimum_sustained_size: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MINIMUM-SUSTAINED-SIZE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    redundancy_handlings: PersistencyFileStorage.RedundancyHandlings | None = (
        field(
            default=None,
            metadata={
                "name": "REDUNDANCY-HANDLINGS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    update_strategy: PersistencyCollectionLevelUpdateStrategyEnum | None = (
        field(
            default=None,
            metadata={
                "name": "UPDATE-STRATEGY",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    version: StrongRevisionLabelString | None = field(
        default=None,
        metadata={
            "name": "VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    delete_strategy: PersistencyDeleteStrategyEnum | None = field(
        default=None,
        metadata={
            "name": "DELETE-STRATEGY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    files: PersistencyFileStorage.Files | None = field(
        default=None,
        metadata={
            "name": "FILES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_number_of_files: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-NUMBER-OF-FILES",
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
    class DeploymentUris:
        persistency_deployment_uri: list[PersistencyDeploymentUri] = field(
            default_factory=list,
            metadata={
                "name": "PERSISTENCY-DEPLOYMENT-URI",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class RedundancyHandlings:
        persistency_redundancy_crc_or_persistency_redundancy_hash_or_persistency_redundancy_m_out_of_n: list[
            PersistencyRedundancyCrc
            | PersistencyRedundancyHash
            | PersistencyRedundancyMOutOfN
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "PERSISTENCY-REDUNDANCY-CRC",
                        "type": PersistencyRedundancyCrc,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-REDUNDANCY-HASH",
                        "type": PersistencyRedundancyHash,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-REDUNDANCY-M-OUT-OF-N",
                        "type": PersistencyRedundancyMOutOfN,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class Files:
        persistency_file: list[PersistencyFile] = field(
            default_factory=list,
            metadata={
                "name": "PERSISTENCY-FILE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

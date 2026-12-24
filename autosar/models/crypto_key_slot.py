from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .boolean import Boolean
from .category_string import CategoryString
from .crypto_algorithm_description import CryptoAlgorithmDescription
from .crypto_key_slot_allowed_modification import (
    CryptoKeySlotAllowedModification,
)
from .crypto_key_slot_content_allowed_usage import (
    CryptoKeySlotContentAllowedUsage,
)
from .crypto_key_slot_design_subtypes_enum import (
    CryptoKeySlotDesignSubtypesEnum,
)
from .crypto_key_slot_type_enum import CryptoKeySlotTypeEnum
from .crypto_object_type_enum import CryptoObjectTypeEnum
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .string import String

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class CryptoKeySlot:
    """
    This meta-class represents the ability to define a concrete key to be
    used for a crypto operation.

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
        object in question. More elaborate documentation, (in particular
        how the object is built or used) should go to "introduction".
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
    :ivar algorithm_descriptions: This aggregation contains the
        collection of crypto algorithm descriptions that can be used in
        the context of the enclosing crypto key slot.
    :ivar allocate_shadow_copy: This attribute defines whether a shadow
        copy of this Key Slot shall be allocated to enable rollback of a
        failed Key Slot update campaign (see interface
        BeginTransaction).
    :ivar crypto_alg_id: This attribute defines a crypto algorithm
        restriction (kAlgIdAny means without restriction). The algorithm
        can be specified partially: family &amp; length, mode, padding.
        Future Crypto Providers can support some crypto algorithms that
        are not well known/ standardized today, therefore AUTOSAR
        doesn't provide a concrete list of crypto algorithms'
        identifiers and doesn't suppose usage of numerical identifiers.
        Instead of this a provider supplier should provide string names
        of supported algorithms in accompanying documentation. The name
        of a crypto algorithm shall follow the rules defined in the
        specification of cryptography for Adaptive Platform.
    :ivar crypto_key_slot_design_ref: This reference identifies the
        CryptoKeySlotDesign from which the referencing CryptoKeySlot was
        derived.
    :ivar crypto_object_type: Object type that can be stored in the
        slot. If this field contains "Undefined" then mSlotCapacity must
        be provided and larger then 0.
    :ivar key_slot_allowed_modification: Restricts how this keySlot may
        be used
    :ivar key_slot_content_allowed_usages: Restriction of allowed usage
        of a key stored to the slot.
    :ivar slot_capacity: Capacity of the slot in bytes to be reserved by
        the stack vendor. One use case is to define this value in case
        that the cryptoObjectType is undefined and the slot size can not
        be deduced from cryptoObjectType and cryptoAlgId. "0" means slot
        size can be deduced from cryptoObjectType and cryptoAlgId.
    :ivar slot_type: This attribute defines whether the keySlot is
        exclusively used by the Application; or whether it is used by
        Stack Services and managed by a Key Manager Application.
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
        type of identifier.  For example, to include a DCE UUID as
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
        name = "CRYPTO-KEY-SLOT"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: CryptoKeySlot.ShortNameFragments | None = field(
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
    annotations: CryptoKeySlot.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    algorithm_descriptions: CryptoKeySlot.AlgorithmDescriptions | None = field(
        default=None,
        metadata={
            "name": "ALGORITHM-DESCRIPTIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    allocate_shadow_copy: Boolean | None = field(
        default=None,
        metadata={
            "name": "ALLOCATE-SHADOW-COPY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    crypto_alg_id: String | None = field(
        default=None,
        metadata={
            "name": "CRYPTO-ALG-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    crypto_key_slot_design_ref: CryptoKeySlot.CryptoKeySlotDesignRef | None = (
        field(
            default=None,
            metadata={
                "name": "CRYPTO-KEY-SLOT-DESIGN-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    crypto_object_type: CryptoObjectTypeEnum | None = field(
        default=None,
        metadata={
            "name": "CRYPTO-OBJECT-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    key_slot_allowed_modification: CryptoKeySlotAllowedModification | None = (
        field(
            default=None,
            metadata={
                "name": "KEY-SLOT-ALLOWED-MODIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    key_slot_content_allowed_usages: (
        CryptoKeySlot.KeySlotContentAllowedUsages | None
    ) = field(
        default=None,
        metadata={
            "name": "KEY-SLOT-CONTENT-ALLOWED-USAGES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    slot_capacity: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SLOT-CAPACITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    slot_type: CryptoKeySlotTypeEnum | None = field(
        default=None,
        metadata={
            "name": "SLOT-TYPE",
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
            "pattern": r"([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?",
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
    class AlgorithmDescriptions:
        crypto_algorithm_description: list[CryptoAlgorithmDescription] = field(
            default_factory=list,
            metadata={
                "name": "CRYPTO-ALGORITHM-DESCRIPTION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class CryptoKeySlotDesignRef(Ref):
        dest: CryptoKeySlotDesignSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class KeySlotContentAllowedUsages:
        crypto_key_slot_content_allowed_usage: list[
            CryptoKeySlotContentAllowedUsage
        ] = field(
            default_factory=list,
            metadata={
                "name": "CRYPTO-KEY-SLOT-CONTENT-ALLOWED-USAGE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

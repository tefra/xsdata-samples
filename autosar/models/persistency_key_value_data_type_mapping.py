from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    DocumentationBlock,
)
from .autosar_data_type_subtypes_enum import AutosarDataTypeSubtypesEnum
from .category_string import CategoryString
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .ref import Ref
from .strong_revision_label_string import StrongRevisionLabelString

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class PersistencyKeyValueDataTypeMapping:
    """
    This meta-class represents the ability to define a mapping between an
    existing data type in a key-value-storage stored by a previous version
    to a new data type used on application software level in the current
    version.

    :ivar desc: This represents a general but brief (one paragraph)
        description what the object in question is about. It is only one
        paragraph! Desc is intended to be collected into overview
        tables. This property helps a human reader to identify the
        object in question.

        More elaborate documentation, (in particular how the object is
        built or used) should go to "introduction".
    :ivar category: The category is a keyword that specializes the
        semantics of the Describable. It affects the expected existence
        of attributes and the applicability of constraints.
    :ivar introduction: This represents more information about how the
        object in question is built or is used. Therefore it is a
        DocumentationBlock.
    :ivar admin_data: This represents the administrative data for the
        describable object.
    :ivar current_data_type_ref: This reference identifies the current
        data type for an existing key-value-pair in the context of the
        enclosing PersistencyKeyValueStorageInterface.
    :ivar previous_contract_version: This attribute identifies the
        contract version in which the previousDataType was used.
    :ivar previous_data_type_ref: This reference identifies the previous
        data type in a key-value-pair existing in the context of the
        enclosing PersistencyKeyValueStorageInterface.
    :ivar previous_executable_version: This attribute identifies the
        version of the Executable in which the previousDataType was
        used.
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
    """

    class Meta:
        name = "PERSISTENCY-KEY-VALUE-DATA-TYPE-MAPPING"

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
    introduction: DocumentationBlock | None = field(
        default=None,
        metadata={
            "name": "INTRODUCTION",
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
    current_data_type_ref: (
        PersistencyKeyValueDataTypeMapping.CurrentDataTypeRef | None
    ) = field(
        default=None,
        metadata={
            "name": "CURRENT-DATA-TYPE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    previous_contract_version: StrongRevisionLabelString | None = field(
        default=None,
        metadata={
            "name": "PREVIOUS-CONTRACT-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    previous_data_type_ref: (
        PersistencyKeyValueDataTypeMapping.PreviousDataTypeRef | None
    ) = field(
        default=None,
        metadata={
            "name": "PREVIOUS-DATA-TYPE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    previous_executable_version: StrongRevisionLabelString | None = field(
        default=None,
        metadata={
            "name": "PREVIOUS-EXECUTABLE-VERSION",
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

    @dataclass(kw_only=True)
    class CurrentDataTypeRef(Ref):
        dest: AutosarDataTypeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class PreviousDataTypeRef(Ref):
        dest: AutosarDataTypeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

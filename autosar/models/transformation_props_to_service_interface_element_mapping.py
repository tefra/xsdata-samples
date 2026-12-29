from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .category_string import CategoryString
from .client_server_operation_subtypes_enum import (
    ClientServerOperationSubtypesEnum,
)
from .field_subtypes_enum import FieldSubtypesEnum
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .tlv_data_id_definition_set_subtypes_enum import (
    TlvDataIdDefinitionSetSubtypesEnum,
)
from .transformation_props_subtypes_enum import TransformationPropsSubtypesEnum
from .trigger_subtypes_enum import TriggerSubtypesEnum
from .variable_data_prototype_subtypes_enum import (
    VariableDataPrototypeSubtypesEnum,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class TransformationPropsToServiceInterfaceElementMapping:
    """
    This meta-class represents the ability to associate a ServiceInterface
    element with TransformationProps.

    The referenced elements of the Service Interface will be serialized
    according to the settings defined in the TransformationProps.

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
    :ivar event_refs: This represents the reference to one or several
        events of one ServiceInterface.
    :ivar field_refs: This represents the reference to one or several
        fields of one ServiceInterface.
    :ivar method_call_refs: This represents the reference to one or
        several method calls of one ServiceInterface.
    :ivar method_refs: This represents the reference to one or several
        methods of one ServiceInterface.
    :ivar method_return_refs: This represents the reference to one or
        several method return of one ServiceInterface.
    :ivar tlv_data_id_definition_refs: This reference identifies the
        TlvDataIdDefinitions relevant for the enclosing
        TransformationPropsToServiceInterfaceMapping.
    :ivar transformation_props_ref: This represents the reference to the
        applicable Serialization properties.
    :ivar trigger_refs: This represents the reference to one or several
        triggers of one ServiceInterface.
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
        name = "TRANSFORMATION-PROPS-TO-SERVICE-INTERFACE-ELEMENT-MAPPING"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: (
        TransformationPropsToServiceInterfaceElementMapping.ShortNameFragments
        | None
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
        TransformationPropsToServiceInterfaceElementMapping.Annotations | None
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
    event_refs: (
        TransformationPropsToServiceInterfaceElementMapping.EventRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "EVENT-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    field_refs: (
        TransformationPropsToServiceInterfaceElementMapping.FieldRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "FIELD-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    method_call_refs: (
        TransformationPropsToServiceInterfaceElementMapping.MethodCallRefs
        | None
    ) = field(
        default=None,
        metadata={
            "name": "METHOD-CALL-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    method_refs: (
        TransformationPropsToServiceInterfaceElementMapping.MethodRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "METHOD-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    method_return_refs: (
        TransformationPropsToServiceInterfaceElementMapping.MethodReturnRefs
        | None
    ) = field(
        default=None,
        metadata={
            "name": "METHOD-RETURN-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tlv_data_id_definition_refs: (
        TransformationPropsToServiceInterfaceElementMapping.TlvDataIdDefinitionRefs
        | None
    ) = field(
        default=None,
        metadata={
            "name": "TLV-DATA-ID-DEFINITION-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transformation_props_ref: (
        TransformationPropsToServiceInterfaceElementMapping.TransformationPropsRef
        | None
    ) = field(
        default=None,
        metadata={
            "name": "TRANSFORMATION-PROPS-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    trigger_refs: (
        TransformationPropsToServiceInterfaceElementMapping.TriggerRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "TRIGGER-REFS",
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
    class EventRefs:
        event_ref: list[
            TransformationPropsToServiceInterfaceElementMapping.EventRefs.EventRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "EVENT-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class EventRef(Ref):
            dest: VariableDataPrototypeSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class FieldRefs:
        field_ref: list[
            TransformationPropsToServiceInterfaceElementMapping.FieldRefs.FieldRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "FIELD-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class FieldRef(Ref):
            dest: FieldSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class MethodCallRefs:
        method_call_ref: list[
            TransformationPropsToServiceInterfaceElementMapping.MethodCallRefs.MethodCallRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "METHOD-CALL-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class MethodCallRef(Ref):
            dest: ClientServerOperationSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class MethodRefs:
        method_ref: list[
            TransformationPropsToServiceInterfaceElementMapping.MethodRefs.MethodRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "METHOD-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class MethodRef(Ref):
            dest: ClientServerOperationSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class MethodReturnRefs:
        method_return_ref: list[
            TransformationPropsToServiceInterfaceElementMapping.MethodReturnRefs.MethodReturnRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "METHOD-RETURN-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class MethodReturnRef(Ref):
            dest: ClientServerOperationSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class TlvDataIdDefinitionRefs:
        tlv_data_id_definition_ref: list[
            TransformationPropsToServiceInterfaceElementMapping.TlvDataIdDefinitionRefs.TlvDataIdDefinitionRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "TLV-DATA-ID-DEFINITION-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class TlvDataIdDefinitionRef(Ref):
            dest: TlvDataIdDefinitionSetSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class TransformationPropsRef(Ref):
        dest: TransformationPropsSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class TriggerRefs:
        trigger_ref: list[
            TransformationPropsToServiceInterfaceElementMapping.TriggerRefs.TriggerRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "TRIGGER-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class TriggerRef(Ref):
            dest: TriggerSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

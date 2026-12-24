from __future__ import annotations

from dataclasses import dataclass, field

from .autosar_data_prototype_subtypes_enum import (
    AutosarDataPrototypeSubtypesEnum,
)
from .data_transformation_subtypes_enum import DataTransformationSubtypesEnum
from .ref import Ref
from .sub_element_mapping import SubElementMapping
from .text_table_mapping import TextTableMapping

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DataPrototypeMapping:
    """
    Defines the mapping of two particular
    [ARMetaClass{VariableDataPrototype}]s,
    [ARMetaClass{ParameterDataPrototype}]s or
    [ARMetaClass{ArgumentDataPrototype}]s with non-equal
    [ARMetaClassRole{shortName}{Referrable}]s, non-equal structure
    (specific condition is described by [constr_1187]), and/or non-equal
    semantic (resolution or range) in context of two different
    [ARMetaClass{SenderReceiverInterface}], [ARMetaClass{NvDataInterface}]
    or [ARMetaClass{ParameterInterface}] or Operations.

    If the semantic is unequal, the following rules apply: The
    [ARMetaClassRole{textTableMapping}{DataprototypeMapping}] is only
    applicable if the referred [ARMetaClass{DataPrototype}]s are typed by
    [ARMetaClass{AutosarDataType}] referring to [ARMetaClass{CompuMethod}]s
    of [ARMetaClassRole{category}{Identifiable}]
    [ARTechTermRef{TEXTTABLE}], [ARTechTermRef{SCALE_LINEAR_AND_TEXTTABLE}]
    or [ARTechTermRef{BITFIELD_TEXTTABLE}]. In the case that the
    [ARMetaClass{DataPrototype}]s are typed by
    [ARMetaClass{AutosarDataType}] either referring to
    [ARMetaClass{CompuMethod}]s of
    [ARMetaClassRole{category}{Identifiable}] [ARTechTermRef{LINEAR}],
    [ARTechTermRef{IDENTICAL}] or referring to no
    [ARMetaClass{CompuMethod}] (which is similar as
    [ARTechTermRef{IDENTICAL}]) the linear conversion factor is calculated
    out of the [ARMetaClassRole{factorSiToUnit}{Unit}] and
    [ARMetaClassRole{offsetSiToUnit}{Unit}] attributes of the referred
    [ARMetaClass{Unit}]s and the [ARMetaClass{CompuRationalCoeffs}] of a
    [ARMetaClassRole{compuInternalToPhys}{CompuMethod}] of the referred
    [ARMetaClass{CompuMethod}]s.

    :ivar first_data_prototype_ref: First to be mapped DataPrototype in
        context of a  SenderReceiverInterface, NvDataInterface,
        ParameterInterface or Operation.
    :ivar first_to_second_data_transformation_ref: This reference
        defines the need to execute the DataTransformation
        &lt;Mip&gt;_&lt;transformerId&gt; functions of the
        transformation chain when communicating from the
        DataPrototypeMapping.firstDataPrototype to the
        DataPrototypeMapping.secondDataPrototype. This reference also
        specifies the reverse DataTransformation
        &lt;Mip&gt;_Inv_&lt;transformerId&gt; functions of the
        transformation chain (i.e. from the
        DataPrototypeMapping.secondDataPrototype to the
        DataPrototypeMapping.firstDataPrototype) if the referenced
        DataTransformation is symmetric, i.e. attribute
        DataTransformation.dataTransformationKind is set to symmetric.
    :ivar second_data_prototype_ref: Second to be mapped DataPrototype
        in context of a  SenderReceiverInterface, NvDataInterface,
        ParameterInterface or Operation.
    :ivar second_to_first_data_transformation_ref: This defines the need
        to execute the reverse DataTransformation
        &lt;Mip&gt;_Inv_&lt;transformerId&gt; functions of the
        transformation chain when communicating from the
        DataPrototypeMapping.secondDataPrototype to the
        DataPrototypeMapping.firstDataPrototype.
    :ivar sub_element_mappings: This represents the owned
        SubelementMapping.
    :ivar text_table_mappings: Applied TextTableMapping(s)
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
        name = "DATA-PROTOTYPE-MAPPING"

    first_data_prototype_ref: (
        DataPrototypeMapping.FirstDataPrototypeRef | None
    ) = field(
        default=None,
        metadata={
            "name": "FIRST-DATA-PROTOTYPE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    first_to_second_data_transformation_ref: (
        DataPrototypeMapping.FirstToSecondDataTransformationRef | None
    ) = field(
        default=None,
        metadata={
            "name": "FIRST-TO-SECOND-DATA-TRANSFORMATION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    second_data_prototype_ref: (
        DataPrototypeMapping.SecondDataPrototypeRef | None
    ) = field(
        default=None,
        metadata={
            "name": "SECOND-DATA-PROTOTYPE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    second_to_first_data_transformation_ref: (
        DataPrototypeMapping.SecondToFirstDataTransformationRef | None
    ) = field(
        default=None,
        metadata={
            "name": "SECOND-TO-FIRST-DATA-TRANSFORMATION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sub_element_mappings: DataPrototypeMapping.SubElementMappings | None = (
        field(
            default=None,
            metadata={
                "name": "SUB-ELEMENT-MAPPINGS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    text_table_mappings: DataPrototypeMapping.TextTableMappings | None = field(
        default=None,
        metadata={
            "name": "TEXT-TABLE-MAPPINGS",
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

    @dataclass(kw_only=True)
    class FirstDataPrototypeRef(Ref):
        dest: AutosarDataPrototypeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class FirstToSecondDataTransformationRef(Ref):
        dest: DataTransformationSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SecondDataPrototypeRef(Ref):
        dest: AutosarDataPrototypeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SecondToFirstDataTransformationRef(Ref):
        dest: DataTransformationSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SubElementMappings:
        sub_element_mapping: list[SubElementMapping] = field(
            default_factory=list,
            metadata={
                "name": "SUB-ELEMENT-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class TextTableMappings:
        text_table_mapping: list[TextTableMapping] = field(
            default_factory=list,
            metadata={
                "name": "TEXT-TABLE-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
                "max_occurs": 2,
            },
        )

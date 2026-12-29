from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    Annotation,
    VariationPoint,
)
from .boolean import Boolean
from .ecuc_abstract_reference_def_subtypes_enum import (
    EcucAbstractReferenceDefSubtypesEnum,
)
from .positive_integer import PositiveInteger
from .ref import Ref
from .referrable_subtypes_enum import ReferrableSubtypesEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class EcucReferenceValue:
    """
    Used to represent a configuration value that has a parameter definition
    of type EcucAbstractReferenceDef (used for all of its specializations
    excluding EcucInstanceReferenceDef).

    :ivar index: Used to support the creation of collections where the
        order has a semantic relevance.
    :ivar definition_ref: Reference to the definition of this
        EcucAbstractReferenceValue subclasses in the ECU Configuration
        Parameter Definition.
    :ivar annotations: Possibility to provide additional notes while
        defining a model element (e.g. the ECU Configuration Parameter
        Values). These are not intended as documentation but are mere
        design notes.
    :ivar is_auto_value: If withAuto is set to "true" for this parameter
        definition the isAutoValue can be set to "true".

        If isAutoValue is set to "true" the actual value will not be
        considered during ECU Configuration but will be (re-)calculated
        by the code generator and stored in the value attribute
        afterwards. These implicit updated values might require a
        re-generation of other modules which reference these values.

        If isAutoValue is not present the default is "false".
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        EcucContainerValue.referenceValue
    :ivar value_ref: Specifies the destination of the reference.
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
        name = "ECUC-REFERENCE-VALUE"

    index: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "INDEX",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    definition_ref: EcucReferenceValue.DefinitionRef | None = field(
        default=None,
        metadata={
            "name": "DEFINITION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    annotations: EcucReferenceValue.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    is_auto_value: Boolean | None = field(
        default=None,
        metadata={
            "name": "IS-AUTO-VALUE",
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
    value_ref: EcucReferenceValue.ValueRef | None = field(
        default=None,
        metadata={
            "name": "VALUE-REF",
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
    class DefinitionRef(Ref):
        dest: EcucAbstractReferenceDefSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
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
    class ValueRef(Ref):
        dest: ReferrableSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

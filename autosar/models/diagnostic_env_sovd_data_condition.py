from __future__ import annotations

from dataclasses import dataclass, field

from .application_assoc_map_element_value_specification import (
    ApplicationAssocMapValueSpecification,
    ArrayValueSpecification,
    CompositeRuleBasedValueSpecification,
    RecordValueSpecification,
)
from .application_rule_based_value_specification import (
    ApplicationRuleBasedValueSpecification,
)
from .application_value_specification import ApplicationValueSpecification
from .constant_reference import ConstantReference
from .diagnostic_compare_type_enum import DiagnosticCompareTypeEnum
from .diagnostic_sovd_content_element_subtypes_enum import (
    DiagnosticSovdContentElementSubtypesEnum,
)
from .not_available_value_specification import NotAvailableValueSpecification
from .numerical_rule_based_value_specification import (
    NumericalRuleBasedValueSpecification,
)
from .numerical_value_specification import NumericalValueSpecification
from .ref import Ref
from .reference_value_specification import ReferenceValueSpecification
from .text_value_specification import TextValueSpecification

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DiagnosticEnvSovdDataCondition:
    """
    A DiagnosticEnvSovdDataCondition is an atomic condition that compares
    the current value of the referenced DiagnosticSovdContentElement with a
    constant value defined by the ValueSpecification.

    All compareTypes are supported.

    :ivar compare_type: This attributes represents the concrete type of
        the comparison.
    :ivar compare_value: This attribute represents a fixed compare value
        taken to evaluate the compare condition. This aggregation
        contains a variation point although it is not variant.
        Therefore, this variation point shall not exist in models. See
        constr_2638.
    :ivar content_element_ref: This reference represents the related
        diagnostic SOVD content element.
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
        name = "DIAGNOSTIC-ENV-SOVD-DATA-CONDITION"

    compare_type: DiagnosticCompareTypeEnum | None = field(
        default=None,
        metadata={
            "name": "COMPARE-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    compare_value: DiagnosticEnvSovdDataCondition.CompareValue | None = field(
        default=None,
        metadata={
            "name": "COMPARE-VALUE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    content_element_ref: (
        DiagnosticEnvSovdDataCondition.ContentElementRef | None
    ) = field(
        default=None,
        metadata={
            "name": "CONTENT-ELEMENT-REF",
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
    class CompareValue:
        choice: (
            ApplicationAssocMapValueSpecification
            | ApplicationRuleBasedValueSpecification
            | ApplicationValueSpecification
            | ArrayValueSpecification
            | CompositeRuleBasedValueSpecification
            | ConstantReference
            | NotAvailableValueSpecification
            | NumericalRuleBasedValueSpecification
            | NumericalValueSpecification
            | RecordValueSpecification
            | ReferenceValueSpecification
            | TextValueSpecification
            | None
        ) = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "APPLICATION-ASSOC-MAP-VALUE-SPECIFICATION",
                        "type": ApplicationAssocMapValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICATION-RULE-BASED-VALUE-SPECIFICATION",
                        "type": ApplicationRuleBasedValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICATION-VALUE-SPECIFICATION",
                        "type": ApplicationValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ARRAY-VALUE-SPECIFICATION",
                        "type": ArrayValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COMPOSITE-RULE-BASED-VALUE-SPECIFICATION",
                        "type": CompositeRuleBasedValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CONSTANT-REFERENCE",
                        "type": ConstantReference,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NOT-AVAILABLE-VALUE-SPECIFICATION",
                        "type": NotAvailableValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NUMERICAL-RULE-BASED-VALUE-SPECIFICATION",
                        "type": NumericalRuleBasedValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NUMERICAL-VALUE-SPECIFICATION",
                        "type": NumericalValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "RECORD-VALUE-SPECIFICATION",
                        "type": RecordValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "REFERENCE-VALUE-SPECIFICATION",
                        "type": ReferenceValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TEXT-VALUE-SPECIFICATION",
                        "type": TextValueSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class ContentElementRef(Ref):
        dest: DiagnosticSovdContentElementSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

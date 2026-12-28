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
from .not_available_value_specification import NotAvailableValueSpecification
from .numerical_rule_based_value_specification import (
    NumericalRuleBasedValueSpecification,
)
from .numerical_value_specification import NumericalValueSpecification
from .ref import Ref
from .reference_value_specification import ReferenceValueSpecification
from .text_value_specification import TextValueSpecification
from .variable_data_prototype_subtypes_enum import (
    VariableDataPrototypeSubtypesEnum,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class NvProvideComSpec:
    """
    Communication attributes of PPortPrototypes with respect to Nv data
    communication on the provided side.

    :ivar ram_block_init_value: This represents the initial value of the
        RAM Block that corresponds to the referenced variable. This
        aggregation contains a variation point although it is not
        variant. Therefore, this variation point shall not exist in
        models. See constr_2638.
    :ivar rom_block_init_value: This represents the initial value of the
        ROM block that corresponds to the referenced variable. This
        aggregation contains a variation point although it is not
        variant. Therefore, this variation point shall not exist in
        models. See constr_2638.
    :ivar variable_ref: This represents the variable for which the
        ComSpec is specified.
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
        name = "NV-PROVIDE-COM-SPEC"

    ram_block_init_value: NvProvideComSpec.RamBlockInitValue | None = field(
        default=None,
        metadata={
            "name": "RAM-BLOCK-INIT-VALUE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    rom_block_init_value: NvProvideComSpec.RomBlockInitValue | None = field(
        default=None,
        metadata={
            "name": "ROM-BLOCK-INIT-VALUE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    variable_ref: NvProvideComSpec.VariableRef | None = field(
        default=None,
        metadata={
            "name": "VARIABLE-REF",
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
    class RamBlockInitValue:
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
    class RomBlockInitValue:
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
    class VariableRef(Ref):
        dest: VariableDataPrototypeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

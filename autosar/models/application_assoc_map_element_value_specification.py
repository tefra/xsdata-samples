from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .application_rule_based_value_specification import (
    ApplicationRuleBasedValueSpecification,
)
from .application_value_specification import ApplicationValueSpecification
from .constant_reference import ConstantReference
from .identifier import Identifier
from .not_available_value_specification import NotAvailableValueSpecification
from .numerical_rule_based_value_specification import (
    NumericalRuleBasedValueSpecification,
)
from .numerical_value_specification import NumericalValueSpecification
from .positive_integer import PositiveInteger
from .reference_value_specification import ReferenceValueSpecification
from .text_value_specification import TextValueSpecification

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ApplicationAssocMapElementValueSpecification:
    """
    This meta-class represents the ability to define the initialization of
    the elements of an ApplicationAssocMapDataType.

    :ivar key: This aggregation represents the initialization of the key
        part of an AssociativeElementValueSpecification. This
        aggregation contains a variation point although it is not
        variant. Therefore, this variation point shall not exist in
        models. See constr_2638.
    :ivar value: This aggregation represents the initialization of the
        value part of an AssociativeElementValueSpecification. This
        aggregation contains a variation point although it is not
        variant. Therefore, this variation point shall not exist in
        models. See constr_2638.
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
        name = "APPLICATION-ASSOC-MAP-ELEMENT-VALUE-SPECIFICATION"

    key: ApplicationAssocMapElementValueSpecification.Key | None = field(
        default=None,
        metadata={
            "name": "KEY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    value: ApplicationAssocMapElementValueSpecification.Value | None = field(
        default=None,
        metadata={
            "name": "VALUE",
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
    class Key:
        application_assoc_map_value_specification: (
            ApplicationAssocMapValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "APPLICATION-ASSOC-MAP-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        application_rule_based_value_specification: (
            ApplicationRuleBasedValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "APPLICATION-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        application_value_specification: (
            ApplicationValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "APPLICATION-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        array_value_specification: ArrayValueSpecification | None = field(
            default=None,
            metadata={
                "name": "ARRAY-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        composite_rule_based_value_specification: (
            CompositeRuleBasedValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "COMPOSITE-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        constant_reference: ConstantReference | None = field(
            default=None,
            metadata={
                "name": "CONSTANT-REFERENCE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        not_available_value_specification: (
            NotAvailableValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "NOT-AVAILABLE-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        numerical_rule_based_value_specification: (
            NumericalRuleBasedValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "NUMERICAL-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        numerical_value_specification: NumericalValueSpecification | None = (
            field(
                default=None,
                metadata={
                    "name": "NUMERICAL-VALUE-SPECIFICATION",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        record_value_specification: RecordValueSpecification | None = field(
            default=None,
            metadata={
                "name": "RECORD-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        reference_value_specification: ReferenceValueSpecification | None = (
            field(
                default=None,
                metadata={
                    "name": "REFERENCE-VALUE-SPECIFICATION",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        text_value_specification: TextValueSpecification | None = field(
            default=None,
            metadata={
                "name": "TEXT-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class Value:
        application_assoc_map_value_specification: (
            ApplicationAssocMapValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "APPLICATION-ASSOC-MAP-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        application_rule_based_value_specification: (
            ApplicationRuleBasedValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "APPLICATION-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        application_value_specification: (
            ApplicationValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "APPLICATION-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        array_value_specification: ArrayValueSpecification | None = field(
            default=None,
            metadata={
                "name": "ARRAY-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        composite_rule_based_value_specification: (
            CompositeRuleBasedValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "COMPOSITE-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        constant_reference: ConstantReference | None = field(
            default=None,
            metadata={
                "name": "CONSTANT-REFERENCE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        not_available_value_specification: (
            NotAvailableValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "NOT-AVAILABLE-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        numerical_rule_based_value_specification: (
            NumericalRuleBasedValueSpecification | None
        ) = field(
            default=None,
            metadata={
                "name": "NUMERICAL-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        numerical_value_specification: NumericalValueSpecification | None = (
            field(
                default=None,
                metadata={
                    "name": "NUMERICAL-VALUE-SPECIFICATION",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        record_value_specification: RecordValueSpecification | None = field(
            default=None,
            metadata={
                "name": "RECORD-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        reference_value_specification: ReferenceValueSpecification | None = (
            field(
                default=None,
                metadata={
                    "name": "REFERENCE-VALUE-SPECIFICATION",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        text_value_specification: TextValueSpecification | None = field(
            default=None,
            metadata={
                "name": "TEXT-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )


@dataclass(kw_only=True)
class ApplicationAssocMapValueSpecification:
    """
    This meta-class represents the ability to define the initialization of
    an ApplicationAssocMapDataType.

    :ivar short_label: This can be used to identify particular value
        specifications for human readers, for example elements of a
        record type.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        ArrayValueSpecification.element Applicable for:
        RecordValueSpecification.field Not Applicable for:
        ApplicationAssocMapElementValueSpecification.key Not Applicable
        for: ApplicationAssocMapElementValueSpecification.value Not
        Applicable for: CalibrationParameterValue.applInitValue Not
        Applicable for: CalibrationParameterValue.implInitValue Not
        Applicable for: CompositeRuleBasedValueSpecification.argument
        Not Applicable for: ConstantSpecification.valueSpec Not
        Applicable for: CryptoServiceKey.developmentValue Not Applicable
        for: DiagnosticEnvDataCondition.compareValue Not Applicable for:
        DiagnosticEnvDataElementCondition.compareValue Not Applicable
        for: DiagnosticEnvSovdDataCondition.compareValue Not Applicable
        for: FieldSenderComSpec.initValue Not Applicable for:
        ISignal.initValue Not Applicable for:
        ISignal.receptionDefaultValue Not Applicable for:
        ISignal.timeoutSubstitutionValue Not Applicable for:
        MetaDataItem.metaDataItemType Not Applicable for:
        NonqueuedReceiverComSpec.initValue Not Applicable for:
        NonqueuedReceiverComSpec.timeoutSubstitutionValue Not Applicable
        for: NonqueuedSenderComSpec.initValue Not Applicable for:
        NvProvideComSpec.ramBlockInitValue Not Applicable for:
        NvProvideComSpec.romBlockInitValue Not Applicable for:
        NvRequireComSpec.initValue Not Applicable for:
        ParameterDataPrototype.initValue Not Applicable for:
        ParameterProvideComSpec.initValue Not Applicable for:
        ParameterRequireComSpec.initValue Not Applicable for:
        PersistencyDataRequiredComSpec.initValue Not Applicable for:
        PersistencyKeyValuePair.initValue Not Applicable for:
        PortDefinedArgumentValue.value Not Applicable for:
        PortPrototypeBlueprintInitValue.value Not Applicable for:
        SomeipEventDeployment.eventReceptionDefaultValue Not Applicable
        for: StateManagementCompareCondition.compareValue Not Applicable
        for: SwDataDefPropsContent.invalidValue Not Applicable for:
        UserDefinedEventDeployment.eventReceptionDefaultValue Not
        Applicable for: VariableDataPrototype.initValue
    :ivar map_element_tuples: This aggregation represents the initial
        values for the elements of the
        ApplicationAssocMapValueSpecification.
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
        name = "APPLICATION-ASSOC-MAP-VALUE-SPECIFICATION"

    short_label: Identifier | None = field(
        default=None,
        metadata={
            "name": "SHORT-LABEL",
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
    map_element_tuples: (
        ApplicationAssocMapValueSpecification.MapElementTuples | None
    ) = field(
        default=None,
        metadata={
            "name": "MAP-ELEMENT-TUPLES",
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
    class MapElementTuples:
        application_assoc_map_element_value_specification: list[
            ApplicationAssocMapElementValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-ASSOC-MAP-ELEMENT-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )


@dataclass(kw_only=True)
class ArrayValueSpecification:
    """
    Specifies the values for an array.

    :ivar short_label: This can be used to identify particular value
        specifications for human readers, for example elements of a
        record type.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        ArrayValueSpecification.element Applicable for:
        RecordValueSpecification.field Not Applicable for:
        ApplicationAssocMapElementValueSpecification.key Not Applicable
        for: ApplicationAssocMapElementValueSpecification.value Not
        Applicable for: CalibrationParameterValue.applInitValue Not
        Applicable for: CalibrationParameterValue.implInitValue Not
        Applicable for: CompositeRuleBasedValueSpecification.argument
        Not Applicable for: ConstantSpecification.valueSpec Not
        Applicable for: CryptoServiceKey.developmentValue Not Applicable
        for: DiagnosticEnvDataCondition.compareValue Not Applicable for:
        DiagnosticEnvDataElementCondition.compareValue Not Applicable
        for: DiagnosticEnvSovdDataCondition.compareValue Not Applicable
        for: FieldSenderComSpec.initValue Not Applicable for:
        ISignal.initValue Not Applicable for:
        ISignal.receptionDefaultValue Not Applicable for:
        ISignal.timeoutSubstitutionValue Not Applicable for:
        MetaDataItem.metaDataItemType Not Applicable for:
        NonqueuedReceiverComSpec.initValue Not Applicable for:
        NonqueuedReceiverComSpec.timeoutSubstitutionValue Not Applicable
        for: NonqueuedSenderComSpec.initValue Not Applicable for:
        NvProvideComSpec.ramBlockInitValue Not Applicable for:
        NvProvideComSpec.romBlockInitValue Not Applicable for:
        NvRequireComSpec.initValue Not Applicable for:
        ParameterDataPrototype.initValue Not Applicable for:
        ParameterProvideComSpec.initValue Not Applicable for:
        ParameterRequireComSpec.initValue Not Applicable for:
        PersistencyDataRequiredComSpec.initValue Not Applicable for:
        PersistencyKeyValuePair.initValue Not Applicable for:
        PortDefinedArgumentValue.value Not Applicable for:
        PortPrototypeBlueprintInitValue.value Not Applicable for:
        SomeipEventDeployment.eventReceptionDefaultValue Not Applicable
        for: StateManagementCompareCondition.compareValue Not Applicable
        for: SwDataDefPropsContent.invalidValue Not Applicable for:
        UserDefinedEventDeployment.eventReceptionDefaultValue Not
        Applicable for: VariableDataPrototype.initValue
    :ivar elements: The value for a single array element. All
        ValueSpecifications aggregated by ArrayValueSpecification shall
        have the same structure.
    :ivar intended_partial_initialization_count: This attribute shall
        only have a meaning for dynamic arrays and shall be taken as a
        sanity check: the number filled in the attribute shall be
        identical to the number of ArrayValueSpecification.element. If
        the attribute does not exist it means that no partial
        initialization is intended.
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
        name = "ARRAY-VALUE-SPECIFICATION"

    short_label: Identifier | None = field(
        default=None,
        metadata={
            "name": "SHORT-LABEL",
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
    elements: ArrayValueSpecification.Elements | None = field(
        default=None,
        metadata={
            "name": "ELEMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    intended_partial_initialization_count: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "INTENDED-PARTIAL-INITIALIZATION-COUNT",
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
    class Elements:
        application_assoc_map_value_specification: list[
            ApplicationAssocMapValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-ASSOC-MAP-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        application_rule_based_value_specification: list[
            ApplicationRuleBasedValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        application_value_specification: list[
            ApplicationValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        array_value_specification: list[ArrayValueSpecification] = field(
            default_factory=list,
            metadata={
                "name": "ARRAY-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        composite_rule_based_value_specification: list[
            CompositeRuleBasedValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "COMPOSITE-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        constant_reference: list[ConstantReference] = field(
            default_factory=list,
            metadata={
                "name": "CONSTANT-REFERENCE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        not_available_value_specification: list[
            NotAvailableValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "NOT-AVAILABLE-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        numerical_rule_based_value_specification: list[
            NumericalRuleBasedValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "NUMERICAL-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        numerical_value_specification: list[NumericalValueSpecification] = (
            field(
                default_factory=list,
                metadata={
                    "name": "NUMERICAL-VALUE-SPECIFICATION",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        record_value_specification: list[RecordValueSpecification] = field(
            default_factory=list,
            metadata={
                "name": "RECORD-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        reference_value_specification: list[ReferenceValueSpecification] = (
            field(
                default_factory=list,
                metadata={
                    "name": "REFERENCE-VALUE-SPECIFICATION",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        text_value_specification: list[TextValueSpecification] = field(
            default_factory=list,
            metadata={
                "name": "TEXT-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )


@dataclass(kw_only=True)
class CompositeRuleBasedValueSpecification:
    """
    This meta-class represents rule-based values for DataPrototypes typed
    by composite AutosarDataTypes.

    :ivar short_label: This can be used to identify particular value
        specifications for human readers, for example elements of a
        record type.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        ArrayValueSpecification.element Applicable for:
        RecordValueSpecification.field Not Applicable for:
        ApplicationAssocMapElementValueSpecification.key Not Applicable
        for: ApplicationAssocMapElementValueSpecification.value Not
        Applicable for: CalibrationParameterValue.applInitValue Not
        Applicable for: CalibrationParameterValue.implInitValue Not
        Applicable for: CompositeRuleBasedValueSpecification.argument
        Not Applicable for: ConstantSpecification.valueSpec Not
        Applicable for: CryptoServiceKey.developmentValue Not Applicable
        for: DiagnosticEnvDataCondition.compareValue Not Applicable for:
        DiagnosticEnvDataElementCondition.compareValue Not Applicable
        for: DiagnosticEnvSovdDataCondition.compareValue Not Applicable
        for: FieldSenderComSpec.initValue Not Applicable for:
        ISignal.initValue Not Applicable for:
        ISignal.receptionDefaultValue Not Applicable for:
        ISignal.timeoutSubstitutionValue Not Applicable for:
        MetaDataItem.metaDataItemType Not Applicable for:
        NonqueuedReceiverComSpec.initValue Not Applicable for:
        NonqueuedReceiverComSpec.timeoutSubstitutionValue Not Applicable
        for: NonqueuedSenderComSpec.initValue Not Applicable for:
        NvProvideComSpec.ramBlockInitValue Not Applicable for:
        NvProvideComSpec.romBlockInitValue Not Applicable for:
        NvRequireComSpec.initValue Not Applicable for:
        ParameterDataPrototype.initValue Not Applicable for:
        ParameterProvideComSpec.initValue Not Applicable for:
        ParameterRequireComSpec.initValue Not Applicable for:
        PersistencyDataRequiredComSpec.initValue Not Applicable for:
        PersistencyKeyValuePair.initValue Not Applicable for:
        PortDefinedArgumentValue.value Not Applicable for:
        PortPrototypeBlueprintInitValue.value Not Applicable for:
        SomeipEventDeployment.eventReceptionDefaultValue Not Applicable
        for: StateManagementCompareCondition.compareValue Not Applicable
        for: SwDataDefPropsContent.invalidValue Not Applicable for:
        UserDefinedEventDeployment.eventReceptionDefaultValue Not
        Applicable for: VariableDataPrototype.initValue
    :ivar rule: This denotes the name of the rule of the
        RuleBasedValueSpecification. The rule determines the calculation
        specification according which the arguments are used to
        calculated the values.
    :ivar arguments: This represents the collection of aggregated
        ValueSpecifications. The last ValueSpecification in the
        collection shall be taken to execute the filling rule. This
        aggregation contains a variation point although it is not
        variant. Therefore, this variation point shall not exist in
        models. See constr_2638.
    :ivar compound_primitive_arguments: This represents the collection
        of aggregated ValueSpecifications for compound primitive data
        type. The last ValueSpecification in the collection shall be
        taken to execute the filling rule.
    :ivar max_size_to_fill: If a rule is chosen which does not fill
        until the end, this determines until which size the rule shall
        fill the values.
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
        name = "COMPOSITE-RULE-BASED-VALUE-SPECIFICATION"

    short_label: Identifier | None = field(
        default=None,
        metadata={
            "name": "SHORT-LABEL",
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
    rule: Identifier | None = field(
        default=None,
        metadata={
            "name": "RULE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    arguments: CompositeRuleBasedValueSpecification.Arguments | None = field(
        default=None,
        metadata={
            "name": "ARGUMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    compound_primitive_arguments: (
        CompositeRuleBasedValueSpecification.CompoundPrimitiveArguments | None
    ) = field(
        default=None,
        metadata={
            "name": "COMPOUND-PRIMITIVE-ARGUMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_size_to_fill: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-SIZE-TO-FILL",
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
    class Arguments:
        application_assoc_map_value_specification: list[
            ApplicationAssocMapValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-ASSOC-MAP-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        array_value_specification: list[ArrayValueSpecification] = field(
            default_factory=list,
            metadata={
                "name": "ARRAY-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        record_value_specification: list[RecordValueSpecification] = field(
            default_factory=list,
            metadata={
                "name": "RECORD-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class CompoundPrimitiveArguments:
        application_rule_based_value_specification: list[
            ApplicationRuleBasedValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        application_value_specification: list[
            ApplicationValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )


@dataclass(kw_only=True)
class RecordValueSpecification:
    """
    Specifies the values for a record.

    :ivar short_label: This can be used to identify particular value
        specifications for human readers, for example elements of a
        record type.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        ArrayValueSpecification.element Applicable for:
        RecordValueSpecification.field Not Applicable for:
        ApplicationAssocMapElementValueSpecification.key Not Applicable
        for: ApplicationAssocMapElementValueSpecification.value Not
        Applicable for: CalibrationParameterValue.applInitValue Not
        Applicable for: CalibrationParameterValue.implInitValue Not
        Applicable for: CompositeRuleBasedValueSpecification.argument
        Not Applicable for: ConstantSpecification.valueSpec Not
        Applicable for: CryptoServiceKey.developmentValue Not Applicable
        for: DiagnosticEnvDataCondition.compareValue Not Applicable for:
        DiagnosticEnvDataElementCondition.compareValue Not Applicable
        for: DiagnosticEnvSovdDataCondition.compareValue Not Applicable
        for: FieldSenderComSpec.initValue Not Applicable for:
        ISignal.initValue Not Applicable for:
        ISignal.receptionDefaultValue Not Applicable for:
        ISignal.timeoutSubstitutionValue Not Applicable for:
        MetaDataItem.metaDataItemType Not Applicable for:
        NonqueuedReceiverComSpec.initValue Not Applicable for:
        NonqueuedReceiverComSpec.timeoutSubstitutionValue Not Applicable
        for: NonqueuedSenderComSpec.initValue Not Applicable for:
        NvProvideComSpec.ramBlockInitValue Not Applicable for:
        NvProvideComSpec.romBlockInitValue Not Applicable for:
        NvRequireComSpec.initValue Not Applicable for:
        ParameterDataPrototype.initValue Not Applicable for:
        ParameterProvideComSpec.initValue Not Applicable for:
        ParameterRequireComSpec.initValue Not Applicable for:
        PersistencyDataRequiredComSpec.initValue Not Applicable for:
        PersistencyKeyValuePair.initValue Not Applicable for:
        PortDefinedArgumentValue.value Not Applicable for:
        PortPrototypeBlueprintInitValue.value Not Applicable for:
        SomeipEventDeployment.eventReceptionDefaultValue Not Applicable
        for: StateManagementCompareCondition.compareValue Not Applicable
        for: SwDataDefPropsContent.invalidValue Not Applicable for:
        UserDefinedEventDeployment.eventReceptionDefaultValue Not
        Applicable for: VariableDataPrototype.initValue
    :ivar fields: The value for a single record field. This could also
        be mapped explicitly to a record element of the data type using
        the shortName of the ValueSpecification. But this would
        introduce a relationship to the data type that is too strong. As
        of now, it is only important that the structure of the data type
        matches the structure of the ValueSpecification independently of
        the shortNames.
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
        name = "RECORD-VALUE-SPECIFICATION"

    short_label: Identifier | None = field(
        default=None,
        metadata={
            "name": "SHORT-LABEL",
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
    fields: RecordValueSpecification.Fields | None = field(
        default=None,
        metadata={
            "name": "FIELDS",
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
    class Fields:
        application_assoc_map_value_specification: list[
            ApplicationAssocMapValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-ASSOC-MAP-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        application_rule_based_value_specification: list[
            ApplicationRuleBasedValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        application_value_specification: list[
            ApplicationValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        array_value_specification: list[ArrayValueSpecification] = field(
            default_factory=list,
            metadata={
                "name": "ARRAY-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        composite_rule_based_value_specification: list[
            CompositeRuleBasedValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "COMPOSITE-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        constant_reference: list[ConstantReference] = field(
            default_factory=list,
            metadata={
                "name": "CONSTANT-REFERENCE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        not_available_value_specification: list[
            NotAvailableValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "NOT-AVAILABLE-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        numerical_rule_based_value_specification: list[
            NumericalRuleBasedValueSpecification
        ] = field(
            default_factory=list,
            metadata={
                "name": "NUMERICAL-RULE-BASED-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        numerical_value_specification: list[NumericalValueSpecification] = (
            field(
                default_factory=list,
                metadata={
                    "name": "NUMERICAL-VALUE-SPECIFICATION",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        record_value_specification: list[RecordValueSpecification] = field(
            default_factory=list,
            metadata={
                "name": "RECORD-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
        reference_value_specification: list[ReferenceValueSpecification] = (
            field(
                default_factory=list,
                metadata={
                    "name": "REFERENCE-VALUE-SPECIFICATION",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )
        text_value_specification: list[TextValueSpecification] = field(
            default_factory=list,
            metadata={
                "name": "TEXT-VALUE-SPECIFICATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

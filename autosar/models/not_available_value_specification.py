from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .identifier import Identifier
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class NotAvailableValueSpecification:
    """
    This meta-class provides the ability to specify a ValueSpecification to
    state that the respective element is not available.

    This ability is needed to support the existence of
    ApplicationRecordElements where attribute isOptional ist set to the
    value true.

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
    :ivar default_pattern: The content of this attribute shall be used
        to initialize gaps in the memory occupied by a structured data
        type in the case that an NotAvailableValueSpecification is used.
        Note that this pattern is only applied during initialization!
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
        name = "NOT-AVAILABLE-VALUE-SPECIFICATION"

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
    default_pattern: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "DEFAULT-PATTERN",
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

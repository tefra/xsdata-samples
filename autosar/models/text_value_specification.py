from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .identifier import Identifier
from .verbatim_string import VerbatimString

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class TextValueSpecification:
    """
    The purpose of TextValueSpecification is to define the labels that
    correspond to enumeration values.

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
    :ivar value: This is the value itself.

        Note that vt uses the | operator to separate the values for the
        different bitfield masks in case that the semantics of the
        related DataPrototype is described by means of a
        BITFIELD_TEXTTABLE in the associated CompuMethod.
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
        name = "TEXT-VALUE-SPECIFICATION"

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
    value: VerbatimString | None = field(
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
            "pattern": r"^(?:([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?)$",
        },
    )

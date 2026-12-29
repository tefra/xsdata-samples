from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .identifier import Identifier
from .sw_axis_cont import SwAxisCont
from .sw_value_cont import SwValueCont

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ApplicationValueSpecification:
    """
    This meta-class represents values for DataPrototypes typed by
    ApplicationDataTypes (this includes in particular compound primitives).

    For further details refer to ASAM CDF 2.0. This meta-class corresponds
    to some extent with SW-INSTANCE in ASAM CDF 2.0.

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
    :ivar category: Specifies to which category of ApplicationDataType
        this ApplicationValueSpecification can be applied (e.g. as an
        initial value), thus imposing constraints on the structure and
        semantics of the contained values, see constr_1006 and
        constr_1519.
    :ivar sw_axis_conts: This represents the axis values of a Compound
        Primitive Data Type (curve or map).

        The first swAxisCont describes the x-axis, the second swAxisCont
        describes the y-axis, the third swAxisCont describes the z-axis.
        In addition to this, the axis can be denoted in swAxisIndex.
    :ivar sw_value_cont: This represents the values of a Compound
        Primitive Data Type.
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
        name = "APPLICATION-VALUE-SPECIFICATION"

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
    category: Identifier | None = field(
        default=None,
        metadata={
            "name": "CATEGORY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sw_axis_conts: ApplicationValueSpecification.SwAxisConts | None = field(
        default=None,
        metadata={
            "name": "SW-AXIS-CONTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sw_value_cont: SwValueCont | None = field(
        default=None,
        metadata={
            "name": "SW-VALUE-CONT",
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
    class SwAxisConts:
        sw_axis_cont: list[SwAxisCont] = field(
            default_factory=list,
            metadata={
                "name": "SW-AXIS-CONT",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

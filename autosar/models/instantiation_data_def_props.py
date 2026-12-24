from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .autosar_parameter_ref import AutosarParameterRef
from .autosar_variable_ref import AutosarVariableRef
from .sw_data_def_props import SwDataDefProps

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class InstantiationDataDefProps:
    """
    This is a general class allowing to apply additional
    [ARMetaClass{SwDataDefProps}] to particular instantiations of a
    [ARMetaClass{DataPrototype}].

    Typically the accessibility and further information like alias names
    for a particular data is modeled on the level of
    [ARMetaClass{DataPrototype}]s (especially
    [ARMetaClass{VariableDataPrototype}]s,
    [ARMetaClass{ParameterDataPrototype}]s). But due to the recursive
    structure of the meta-model concerning data types (a composite (data)
    type consists out of data prototypes) a part of the MCD information is
    described in the data type (in case of
    [ARMetaClass{ApplicationCompositeDataType}]). This is a strong
    restriction in the reuse of data typed because the data type should be
    re-used for different [ARMetaClass{VariableDataPrototype}]s and
    [ARMetaClass{ParameterDataPrototype}]s to guarantee type compatibility
    on C-implementation level (e.g. data of a Port is stored in PIM or a
    [ARMetaClass{ParameterDataPrototype}] used as ROM Block and shall be
    typed by the same data type as NVRAM Block). This class overcomes such
    a restriction if applied properly.

    :ivar parameter_instance: This reference identifies the particular
        [ARMetaClass{DataPrototype}] (defined in the context of a
        composite [ARMetaClass{ParameterDataPrototype}]) on which the
        swDataDefProps shall be applied.
    :ivar sw_data_def_props: These are the particular data definition
        properties which shall be applied This aggregation contains a
        variation point although it is not variant. Therefore, this
        variation point shall not exist in models. See constr_2638.
    :ivar variable_instance: This reference identifies the particular
        [ARMetaClass{DataPrototype}] (defined in the context of a
        composite [ARMetaClass{VariableDataPrototype}]) on which the
        swDataDefProps shall be applied.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        NvBlockDescriptor.instantiationDataDefProps Applicable for:
        ParameterSwComponentType.instantiationDataDefProps Applicable
        for: SwcInternalBehavior.instantiationDataDefProps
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
        name = "INSTANTIATION-DATA-DEF-PROPS"

    parameter_instance: AutosarParameterRef | None = field(
        default=None,
        metadata={
            "name": "PARAMETER-INSTANCE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sw_data_def_props: SwDataDefProps | None = field(
        default=None,
        metadata={
            "name": "SW-DATA-DEF-PROPS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    variable_instance: AutosarVariableRef | None = field(
        default=None,
        metadata={
            "name": "VARIABLE-INSTANCE",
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

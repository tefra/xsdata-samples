from __future__ import annotations

from dataclasses import dataclass, field

from .data_prototype_in_port_interface_ref import (
    DataPrototypeInPortInterfaceRef as DataPrototypeInPortInterfaceRefDataPrototypeInPortInterfaceRef,
)
from .data_prototype_transformation_props_ident import (
    DataPrototypeTransformationPropsIdent,
)
from .data_prototype_with_application_data_type_in_system_ref import (
    DataPrototypeWithApplicationDataTypeInSystemRef,
)
from .implementation_data_type_element_in_port_interface_ref import (
    ImplementationDataTypeElementInPortInterfaceRef,
)
from .implementation_data_type_element_in_system_ref import (
    ImplementationDataTypeElementInSystemRef,
)
from .ref import Ref
from .sw_data_def_props import SwDataDefProps
from .transformation_props_subtypes_enum import TransformationPropsSubtypesEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DataPrototypeTransformationProps:
    """
    DataPrototypeTransformationProps allows to set the attributes for the
    different TransformationTechnologies that are DataPrototype specific.

    :ivar data_protototype_in_port_interface_ref: Reference to a
        DataPrototype that is transported in the serialized ISignal.
    :ivar data_prototype_in_port_interface_ref: Reference to a
        DataPrototype that is transported in the serialized ISignal.
    :ivar data_prototype_ref: Reference to a DataPrototype that is
        transported in the serialized ISignal.
    :ivar ident: This adds the ability to add a shortName to
        DataPrototypeTransformationProps. Please note that the
        short-name needs to be provided if the splitable mechanism is
        used.
    :ivar network_representation_props: Specification of the actual
        network representation for the referenced primitive
        DataPrototype. If a network representation is provided then the
        baseType shall be used by the Transformer as input for the
        serialization/deserilaization. This aggregation contains a
        variation point although it is not variant. Therefore, this
        variation point shall not exist in models. See constr_2638.
    :ivar transformation_props_ref: Collection of AutosarDataPrototype
        related configuration settings for a transformer.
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
        name = "DATA-PROTOTYPE-TRANSFORMATION-PROPS"

    data_protototype_in_port_interface_ref: (
        DataPrototypeTransformationProps.DataProtototypeInPortInterfaceRef
        | None
    ) = field(
        default=None,
        metadata={
            "name": "DATA-PROTOTOTYPE-IN-PORT-INTERFACE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    data_prototype_in_port_interface_ref: (
        DataPrototypeTransformationProps.DataPrototypeInPortInterfaceRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DATA-PROTOTYPE-IN-PORT-INTERFACE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    data_prototype_ref: (
        DataPrototypeTransformationProps.DataPrototypeRef | None
    ) = field(
        default=None,
        metadata={
            "name": "DATA-PROTOTYPE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ident: DataPrototypeTransformationPropsIdent | None = field(
        default=None,
        metadata={
            "name": "IDENT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_representation_props: SwDataDefProps | None = field(
        default=None,
        metadata={
            "name": "NETWORK-REPRESENTATION-PROPS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transformation_props_ref: (
        DataPrototypeTransformationProps.TransformationPropsRef | None
    ) = field(
        default=None,
        metadata={
            "name": "TRANSFORMATION-PROPS-REF",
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
    class DataProtototypeInPortInterfaceRef:
        data_prototype_in_port_interface_ref_or_implementation_data_type_element_in_port_interface_ref: (
            DataPrototypeInPortInterfaceRefDataPrototypeInPortInterfaceRef
            | ImplementationDataTypeElementInPortInterfaceRef
            | None
        ) = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "DATA-PROTOTYPE-IN-PORT-INTERFACE-REF",
                        "type": DataPrototypeInPortInterfaceRefDataPrototypeInPortInterfaceRef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IMPLEMENTATION-DATA-TYPE-ELEMENT-IN-PORT-INTERFACE-REF",
                        "type": ImplementationDataTypeElementInPortInterfaceRef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class DataPrototypeInPortInterfaceRef:
        data_prototype_in_port_interface_ref_or_implementation_data_type_element_in_port_interface_ref: (
            DataPrototypeInPortInterfaceRefDataPrototypeInPortInterfaceRef
            | ImplementationDataTypeElementInPortInterfaceRef
            | None
        ) = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "DATA-PROTOTYPE-IN-PORT-INTERFACE-REF",
                        "type": DataPrototypeInPortInterfaceRefDataPrototypeInPortInterfaceRef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IMPLEMENTATION-DATA-TYPE-ELEMENT-IN-PORT-INTERFACE-REF",
                        "type": ImplementationDataTypeElementInPortInterfaceRef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class DataPrototypeRef:
        data_prototype_with_application_data_type_in_system_ref_or_implementation_data_type_element_in_system_ref: (
            DataPrototypeWithApplicationDataTypeInSystemRef
            | ImplementationDataTypeElementInSystemRef
            | None
        ) = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "DATA-PROTOTYPE-WITH-APPLICATION-DATA-TYPE-IN-SYSTEM-REF",
                        "type": DataPrototypeWithApplicationDataTypeInSystemRef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IMPLEMENTATION-DATA-TYPE-ELEMENT-IN-SYSTEM-REF",
                        "type": ImplementationDataTypeElementInSystemRef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class TransformationPropsRef(Ref):
        dest: TransformationPropsSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

from __future__ import annotations

from dataclasses import dataclass, field

from .ecuc_add_info_param_def import EcucAddInfoParamDef
from .ecuc_boolean_param_def import EcucBooleanParamDef
from .ecuc_choice_container_def import (
    EcucChoiceContainerDef,
    EcucParamConfContainerDef,
)
from .ecuc_choice_reference_def import EcucChoiceReferenceDef
from .ecuc_destination_uri_nesting_contract_enum import (
    EcucDestinationUriNestingContractEnum,
)
from .ecuc_enumeration_param_def import EcucEnumerationParamDef
from .ecuc_float_param_def import EcucFloatParamDef
from .ecuc_foreign_reference_def import EcucForeignReferenceDef
from .ecuc_function_name_def import EcucFunctionNameDef
from .ecuc_instance_reference_def import EcucInstanceReferenceDef
from .ecuc_integer_param_def import EcucIntegerParamDef
from .ecuc_linker_symbol_def import EcucLinkerSymbolDef
from .ecuc_multiline_string_param_def import EcucMultilineStringParamDef
from .ecuc_reference_def import EcucReferenceDef
from .ecuc_string_param_def import EcucStringParamDef
from .ecuc_symbolic_name_reference_def import EcucSymbolicNameReferenceDef
from .ecuc_uri_reference_def import EcucUriReferenceDef

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class EcucDestinationUriPolicy:
    """
    The EcucDestinationUriPolicy describes the EcucContainerDef that will
    be targeted by EcucUriReferenceDefs.

    The type of the description is dependent of the
    destinationUriNestingContract attribute.

    :ivar containers: Description of the targetContainer in case that
        the destinationUriNestingPolicy is set to targetContainer. In
        all other cases the subContainers of the target container are
        defined here.
    :ivar destination_uri_nesting_contract: This attribute defines how
        the referenced target EcucContainerDef is described.
    :ivar parameters: Description of parameters that are contained in
        the target container.
    :ivar references: Description of references that are contained in
        the target container.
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
        name = "ECUC-DESTINATION-URI-POLICY"

    containers: EcucDestinationUriPolicy.Containers | None = field(
        default=None,
        metadata={
            "name": "CONTAINERS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    destination_uri_nesting_contract: (
        EcucDestinationUriNestingContractEnum | None
    ) = field(
        default=None,
        metadata={
            "name": "DESTINATION-URI-NESTING-CONTRACT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    parameters: EcucDestinationUriPolicy.Parameters | None = field(
        default=None,
        metadata={
            "name": "PARAMETERS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    references: EcucDestinationUriPolicy.References | None = field(
        default=None,
        metadata={
            "name": "REFERENCES",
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
    class Containers:
        ecuc_choice_container_def_or_ecuc_param_conf_container_def: list[
            EcucChoiceContainerDef | EcucParamConfContainerDef
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "ECUC-CHOICE-CONTAINER-DEF",
                        "type": EcucChoiceContainerDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-PARAM-CONF-CONTAINER-DEF",
                        "type": EcucParamConfContainerDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class Parameters:
        choice: list[
            EcucAddInfoParamDef
            | EcucBooleanParamDef
            | EcucEnumerationParamDef
            | EcucFloatParamDef
            | EcucFunctionNameDef
            | EcucIntegerParamDef
            | EcucLinkerSymbolDef
            | EcucMultilineStringParamDef
            | EcucStringParamDef
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "ECUC-ADD-INFO-PARAM-DEF",
                        "type": EcucAddInfoParamDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-BOOLEAN-PARAM-DEF",
                        "type": EcucBooleanParamDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-ENUMERATION-PARAM-DEF",
                        "type": EcucEnumerationParamDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-FLOAT-PARAM-DEF",
                        "type": EcucFloatParamDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-FUNCTION-NAME-DEF",
                        "type": EcucFunctionNameDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-INTEGER-PARAM-DEF",
                        "type": EcucIntegerParamDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-LINKER-SYMBOL-DEF",
                        "type": EcucLinkerSymbolDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-MULTILINE-STRING-PARAM-DEF",
                        "type": EcucMultilineStringParamDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-STRING-PARAM-DEF",
                        "type": EcucStringParamDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class References:
        choice: list[
            EcucChoiceReferenceDef
            | EcucForeignReferenceDef
            | EcucInstanceReferenceDef
            | EcucReferenceDef
            | EcucSymbolicNameReferenceDef
            | EcucUriReferenceDef
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "ECUC-CHOICE-REFERENCE-DEF",
                        "type": EcucChoiceReferenceDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-FOREIGN-REFERENCE-DEF",
                        "type": EcucForeignReferenceDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-INSTANCE-REFERENCE-DEF",
                        "type": EcucInstanceReferenceDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-REFERENCE-DEF",
                        "type": EcucReferenceDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
                        "type": EcucSymbolicNameReferenceDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-URI-REFERENCE-DEF",
                        "type": EcucUriReferenceDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.abstract_general_operation_parameter_type import (
    AbstractGeneralOperationParameterType,
)
from aixm.models.actuate_type import ActuateType
from aixm.models.maximum_occurs import MaximumOccurs
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.operation_parameter_1 import OperationParameter1
from aixm.models.show_type import ShowType
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGeneralOperationParameterPropertyType:
    """
    gml:AbstractGeneralOperationParameterPropertyType is a property type
    for association roles to an operation parameter or group, either
    referencing or containing the definition of that parameter or group.
    """

    operation_parameter_group_or_operation_parameter: (
        OperationParameterGroup | OperationParameter1 | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OperationParameterGroup",
                    "type": ForwardRef("OperationParameterGroup"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OperationParameter",
                    "type": OperationParameter1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    type_value: TypeType = field(
        init=False,
        default=TypeType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    arcrole: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: ShowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    actuate: ActuateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )
    remote_schema: str | None = field(
        default=None,
        metadata={
            "name": "remoteSchema",
            "type": "Attribute",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )


@dataclass(kw_only=True)
class GeneralOperationParameter(AbstractGeneralOperationParameterPropertyType):
    class Meta:
        name = "generalOperationParameter"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class IncludesParameter(AbstractGeneralOperationParameterPropertyType):
    class Meta:
        name = "includesParameter"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Parameter(AbstractGeneralOperationParameterPropertyType):
    """
    gml:parameter is an association to an operation parameter or parameter
    group.
    """

    class Meta:
        name = "parameter"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UsesParameter(AbstractGeneralOperationParameterPropertyType):
    class Meta:
        name = "usesParameter"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class OperationParameterGroupType(AbstractGeneralOperationParameterType):
    maximum_occurs: MaximumOccurs | None = field(
        default=None,
        metadata={
            "name": "maximumOccurs",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    choice: list[
        UsesParameter
        | GeneralOperationParameter
        | IncludesParameter
        | Parameter
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesParameter",
                    "type": UsesParameter,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "generalOperationParameter",
                    "type": GeneralOperationParameter,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "includesParameter",
                    "type": IncludesParameter,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "parameter",
                    "type": Parameter,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
            "min_occurs": 2,
        },
    )


@dataclass(kw_only=True)
class OperationParameterGroup(OperationParameterGroupType):
    """
    gml:OperationParameterGroup is the definition of a group of parameters
    used by an operation method.

    This complex type is expected to be used or extended for all applicable
    operation methods, without defining operation-method-specialized
    element names. The generalOperationParameter elements are an unordered
    list of associations to the set of operation parameters that are
    members of this group.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"

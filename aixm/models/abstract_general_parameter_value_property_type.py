from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.abstract_general_parameter_value_type import (
    AbstractGeneralParameterValueType,
)
from aixm.models.group import Group
from aixm.models.parameter_value_1 import ParameterValue1
from aixm.models.values_of_group import ValuesOfGroup

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGeneralParameterValuePropertyType:
    """
    gml:AbstractGeneralParameterValuePropertyType is a property type for
    inline association roles to a parameter value or group of parameter
    values, always containing the values.
    """

    parameter_value_group_or_parameter_value: (
        ParameterValueGroup | ParameterValue1 | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ParameterValueGroup",
                    "type": ForwardRef("ParameterValueGroup"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ParameterValue",
                    "type": ParameterValue1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class IncludesValue(AbstractGeneralParameterValuePropertyType):
    class Meta:
        name = "includesValue"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ParameterValue2(AbstractGeneralParameterValuePropertyType):
    """
    gml:parameterValue is a composition association to a parameter value or
    group of parameter values used by a coordinate operation.
    """

    class Meta:
        name = "parameterValue"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UsesValue(AbstractGeneralParameterValuePropertyType):
    class Meta:
        name = "usesValue"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ParameterValueGroupType(AbstractGeneralParameterValueType):
    includes_value_or_uses_value_or_parameter_value: list[
        IncludesValue | UsesValue | ParameterValue2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "includesValue",
                    "type": IncludesValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesValue",
                    "type": UsesValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "parameterValue",
                    "type": ParameterValue2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    values_of_group_or_group: ValuesOfGroup | Group | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "valuesOfGroup",
                    "type": ValuesOfGroup,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "group",
                    "type": Group,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class ParameterValueGroup(ParameterValueGroupType):
    """
    gml:ParameterValueGroup is a group of related parameter values.

    The same group can be repeated more than once in a Conversion,
    Transformation, or higher level ParameterValueGroup, if those instances
    contain different values of one or more parameterValues which suitably
    distinquish among those groups. This concrete complex type can be used
    for operation methods without using an Application Schema that defines
    operation-method-specialized element names and contents. This complex
    type may be used, extended, or restricted for well-known operation
    methods, especially for methods with only one instance. The
    parameterValue elements are an unordered set of composition association
    roles to the parameter values and groups of values included in this
    group.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"

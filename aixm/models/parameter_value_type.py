from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_general_parameter_value_type import (
    AbstractGeneralParameterValueType,
)
from aixm.models.boolean_value import BooleanValue
from aixm.models.dms_angle_value import DmsAngleValue
from aixm.models.integer_value import IntegerValue
from aixm.models.integer_value_list import IntegerValueList
from aixm.models.operation_parameter_2 import OperationParameter2
from aixm.models.string_value import StringValue
from aixm.models.value import Value
from aixm.models.value_file import ValueFile
from aixm.models.value_list import ValueList
from aixm.models.value_of_parameter import ValueOfParameter

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ParameterValueType(AbstractGeneralParameterValueType):
    choice: (
        Value
        | DmsAngleValue
        | StringValue
        | IntegerValue
        | BooleanValue
        | ValueList
        | IntegerValueList
        | ValueFile
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "value",
                    "type": Value,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "dmsAngleValue",
                    "type": DmsAngleValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "stringValue",
                    "type": StringValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "integerValue",
                    "type": IntegerValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "booleanValue",
                    "type": BooleanValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "valueList",
                    "type": ValueList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "integerValueList",
                    "type": IntegerValueList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "valueFile",
                    "type": ValueFile,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    value_of_parameter_or_operation_parameter: (
        ValueOfParameter | OperationParameter2 | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "valueOfParameter",
                    "type": ValueOfParameter,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "operationParameter",
                    "type": OperationParameter2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )

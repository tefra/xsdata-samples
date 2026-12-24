from __future__ import annotations

from dataclasses import dataclass

from aixm.models.operation_parameter_property_type import (
    OperationParameterPropertyType,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class OperationParameter2(OperationParameterPropertyType):
    """
    gml:operationParameter is an association role to the operation
    parameter of which this is a value.
    """

    class Meta:
        name = "operationParameter"
        namespace = "http://www.opengis.net/gml/3.2"

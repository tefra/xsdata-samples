from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_general_parameter_value_type import (
    AbstractGeneralParameterValueType,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGeneralParameterValue(AbstractGeneralParameterValueType):
    """
    gml:AbstractGeneralParameterValue is an abstract parameter value or
    group of parameter values.

    This abstract complexType is expected to be extended and restricted for
    well-known operation methods with many instances, in Application
    Schemas that define operation-method-specialized element names and
    contents. Specific parameter value elements are directly contained in
    concrete subtypes, not in this abstract type. All concrete types
    derived from this type shall extend this type to include one "...Value"
    element with an appropriate type, which should be one of the element
    types allowed in the ParameterValueType. In addition, all derived
    concrete types shall extend this type to include a "operationParameter"
    property element that references one element substitutable for the
    "OperationParameter" object element.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"

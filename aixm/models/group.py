from __future__ import annotations

from dataclasses import dataclass

from aixm.models.operation_parameter_group_property_type import (
    OperationParameterGroupPropertyType,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Group(OperationParameterGroupPropertyType):
    """
    gml:group is an association role to the operation parameter group for
    which this element provides parameter values.
    """

    class Meta:
        name = "group"
        namespace = "http://www.opengis.net/gml/3.2"

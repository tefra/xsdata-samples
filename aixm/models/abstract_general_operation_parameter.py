from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_general_operation_parameter_type import (
    AbstractGeneralOperationParameterType,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGeneralOperationParameter(AbstractGeneralOperationParameterType):
    """
    gml:GeneralOperationParameter is the abstract definition of a parameter
    or group of parameters used by an operation method.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .error_code_structure import ErrorCodeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ParametersIgnoredErrorStructure(ErrorCodeStructure):
    """
    Type for Parameters Ignored Error:. +SIRI v2.0.

    Attributes:
        parameter_name: Name of the unsupported parameter.
    """

    parameter_name: Sequence[str] = field(
        default_factory=list,
        metadata={
            "name": "ParameterName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

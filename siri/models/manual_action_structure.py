from __future__ import annotations

from dataclasses import dataclass

from siri.models.parameterised_action_structure import (
    ParameterisedActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ManualActionStructure(ParameterisedActionStructure):
    """
    Type for Action Publish SITUATION to Manual publication channel.
    """

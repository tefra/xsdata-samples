from __future__ import annotations

from dataclasses import dataclass

from siri.models.manual_action_structure import ManualActionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ManualAction(ManualActionStructure):
    """
    Action: Publish SITUATION to Manual publication channel.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

from __future__ import annotations

from dataclasses import dataclass

from siri.models.notify_by_pager_action_structure import (
    NotifyByPagerActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NotifyByPagerAction(NotifyByPagerActionStructure):
    """
    Action: Publish SITUATION To pager.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.pushed_action_structure import PushedActionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NotifyByPagerActionStructure(PushedActionStructure):
    """
    Type for Notify user by Pager.

    :ivar pager_group_ref: Reference to a pager group to be notified.
    :ivar pager: Pager number of pager to be notified.
    """

    pager_group_ref: str | None = field(
        default=None,
        metadata={
            "name": "PagerGroupRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    pager: str | None = field(
        default=None,
        metadata={
            "name": "Pager",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

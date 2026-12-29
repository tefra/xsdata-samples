from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .suitability import Suitability
from .user_need import UserNeed

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerAccessibilityNeedsStructure:
    """
    Type for accessibility needs.

    Records the requirements of a passenger that may affect choice of
    facilities.

    Attributes:
        accompanied_by_carer: Whether the passenger is accompanied by a
            carer or assistant.
        user_needs: Mobility needs of a user.
        suitabilities: Suitability needs of a user.
    """

    accompanied_by_carer: bool | None = field(
        default=None,
        metadata={
            "name": "AccompaniedByCarer",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    user_needs: PassengerAccessibilityNeedsStructure.UserNeeds | None = field(
        default=None,
        metadata={
            "name": "userNeeds",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    suitabilities: (
        PassengerAccessibilityNeedsStructure.Suitabilities | None
    ) = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class UserNeeds:
        user_need: Sequence[UserNeed] = field(
            default_factory=list,
            metadata={
                "name": "UserNeed",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )

    @dataclass(kw_only=True)
    class Suitabilities:
        suitability: Sequence[Suitability] = field(
            default_factory=list,
            metadata={
                "name": "Suitability",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )

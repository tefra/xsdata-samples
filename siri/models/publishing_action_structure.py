from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affects_scope_structure import AffectsScopeStructure
from siri.models.passenger_information_action import PassengerInformationAction
from siri.models.scope_type_enumeration import ScopeTypeEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PublishingActionStructure:
    """
    Type for description of the whole action to be published (extends
    SIRI-SX v2.0p).

    :ivar publish_at_scope: Defines the information area where the
        action has to be published.
    :ivar passenger_information_action: Description of the whole
        passenger information of one action.
    """

    publish_at_scope: PublishingActionStructure.PublishAtScope = field(
        metadata={
            "name": "PublishAtScope",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    passenger_information_action: list[PassengerInformationAction] = field(
        default_factory=list,
        metadata={
            "name": "PassengerInformationAction",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class PublishAtScope:
        scope_type: ScopeTypeEnumeration | None = field(
            default=None,
            metadata={
                "name": "ScopeType",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        affects: AffectsScopeStructure = field(
            metadata={
                "name": "Affects",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )

from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from travelport.models.advtype import Advtype
from travelport.models.chgtype import Chgtype
from travelport.models.maxtype import Maxtype
from travelport.models.mintype import Mintype
from travelport.models.othtype import Othtype

__NAMESPACE__ = "http://www.travelport.com/schema/air_v52_0"


@dataclass(kw_only=True)
class FareRulesFilter:
    """
    Fare Rules Filter about this fare component.

    Applicable Providers are 1P,1G,1V.

    Parameters
    ----------
    refundability
        Refundability/Penalty Fare Rules about this fare component.
    latest_ticketing_time
        For Future Use
    chg
        For Penalties
    min
        For Minimum Stay
    max
        For Maximum Stay
    adv
        For Advance Res/Tkt
    oth
        Other
    """

    class Meta:
        namespace = "http://www.travelport.com/schema/air_v52_0"

    refundability: FareRulesFilter.Refundability | None = field(
        default=None,
        metadata={
            "name": "Refundability",
            "type": "Element",
        },
    )
    latest_ticketing_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "LatestTicketingTime",
            "type": "Element",
        },
    )
    chg: Chgtype | None = field(
        default=None,
        metadata={
            "name": "CHG",
            "type": "Element",
        },
    )
    min: Mintype | None = field(
        default=None,
        metadata={
            "name": "MIN",
            "type": "Element",
        },
    )
    max: Maxtype | None = field(
        default=None,
        metadata={
            "name": "MAX",
            "type": "Element",
        },
    )
    adv: Advtype | None = field(
        default=None,
        metadata={
            "name": "ADV",
            "type": "Element",
        },
    )
    oth: Othtype | None = field(
        default=None,
        metadata={
            "name": "OTH",
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class Refundability:
        """
        Parameters
        ----------
        value
            Currently returned: FullyRefundable (1G,1V),
            RefundableWithPenalty (1G,1V), Refundable (1P),  NonRefundable
            (1G,1V,1P).Refundable.
        """

        value: str = field(
            metadata={
                "name": "Value",
                "type": "Attribute",
            }
        )

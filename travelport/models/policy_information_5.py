from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.remark_5 import Remark5
from travelport.models.type_policy_4 import TypePolicy4

__NAMESPACE__ = "http://www.travelport.com/schema/common_v37_0"


@dataclass(kw_only=True)
class PolicyInformation5:
    """
    Policy Information required for File Finishing.

    Parameters
    ----------
    reason_code
        Reason Code
    type_value
        Policy Type - Air, Hotel, Car, Rail, Ticketing
    name
        Policy Name
    out_of_policy
        In Policy / Out of Policy Indicator
    segment_ref
    """

    class Meta:
        name = "PolicyInformation"
        namespace = "http://www.travelport.com/schema/common_v37_0"

    reason_code: PolicyInformation5.ReasonCode | None = field(
        default=None,
        metadata={
            "name": "ReasonCode",
            "type": "Element",
        },
    )
    type_value: TypePolicy4 = field(
        metadata={
            "name": "Type",
            "type": "Attribute",
        }
    )
    name: object | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Attribute",
        },
    )
    out_of_policy: bool | None = field(
        default=None,
        metadata={
            "name": "OutOfPolicy",
            "type": "Attribute",
        },
    )
    segment_ref: str | None = field(
        default=None,
        metadata={
            "name": "SegmentRef",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class ReasonCode:
        """
        Parameters
        ----------
        out_of_policy
            Reason Code - Out of Policy
        purpose_of_trip
            Reason Code -Purpose of Trip
        remark
        """

        out_of_policy: str | None = field(
            default=None,
            metadata={
                "name": "OutOfPolicy",
                "type": "Element",
            },
        )
        purpose_of_trip: str | None = field(
            default=None,
            metadata={
                "name": "PurposeOfTrip",
                "type": "Element",
            },
        )
        remark: Remark5 | None = field(
            default=None,
            metadata={
                "name": "Remark",
                "type": "Element",
            },
        )

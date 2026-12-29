from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://xmlns.generali.com/services/program/FeedbackProgramService/v1"
)


@dataclass(kw_only=True)
class LocalPoliciesTypeLocalPolicyPartyIdsPartyId:
    class Meta:
        global_type = False

    value: str = field()
    party_type: str | None = field(
        default=None,
        metadata={
            "name": "PartyType",
            "type": "Attribute",
            "doc": (
                "Party type will be one of the following: INS - Insured CED - "
                "Cedant REI - Reinsurer BRK - Broker INC - Insurer"
            ),
        },
    )
    party_guns: str = field(
        metadata={
            "name": "PartyGUNS",
            "type": "Attribute",
        }
    )

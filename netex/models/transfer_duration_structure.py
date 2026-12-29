from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransferDurationStructure:
    """
    Type for TRANSFER DURATION.

    Attributes:
        default_duration: Default time needed for a traveller to make a
            TRANSFER.
        frequent_traveller_duration: Time for a traveller familiar with
            the journey to make transfer.
        occasional_traveller_duration: Time for an Occasional Traveller
            to make a TRANSFER.
        mobility_restricted_traveller_duration: Time for a Mobility
            Restricted traveller to make a TRANSFER.
    """

    default_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "DefaultDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    frequent_traveller_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "FrequentTravellerDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    occasional_traveller_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "OccasionalTravellerDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    mobility_restricted_traveller_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MobilityRestrictedTravellerDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

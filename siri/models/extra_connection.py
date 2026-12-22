from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.dated_call_ref import DatedCallRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ExtraConnection:
    """
    :ivar feeder_call_ref: Call from which the interchange is starting
    :ivar fetcher_call_ref: Call to which the interchange is ending
    :ivar max_wait_for_feeder_duration: Maximum waiting time for the
        feeder at this new INTERCHANGE
    :ivar min_change_duration: Minimum duration needed for a passenger
        to use the INTERCHANGE
    :ivar stay_seated: Whether the interchange has the same physical
        vehicle is both the feeder and the fetcher, allowing passenger
        to stay in the vehicle.
    :ivar is_exposed_to_staff: Whether the staff should be informed of
        this INTERCHANGE Default is true
    :ivar is_exposed_to_passengers: Whether passengers should be
        informed of this INTERCHANGE Default is true
    """

    feeder_call_ref: DatedCallRef = field(
        metadata={
            "name": "FeederCallRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    fetcher_call_ref: DatedCallRef = field(
        metadata={
            "name": "FetcherCallRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    max_wait_for_feeder_duration: XmlDuration = field(
        metadata={
            "name": "MaxWaitForFeederDuration",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    min_change_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinChangeDuration",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stay_seated: bool | None = field(
        default=None,
        metadata={
            "name": "StaySeated",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    is_exposed_to_staff: bool | None = field(
        default=None,
        metadata={
            "name": "IsExposedToStaff",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    is_exposed_to_passengers: bool | None = field(
        default=None,
        metadata={
            "name": "IsExposedToPassengers",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )

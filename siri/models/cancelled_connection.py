from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.dated_call_ref import DatedCallRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CancelledConnection:
    """
    :ivar feeder_call_ref: Call from which the interchange is starting
    :ivar fetcher_call_ref: Call to which the interchange is ending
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

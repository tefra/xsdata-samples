from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.dated_call_ref import DatedCallRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ModifiedConnection:
    """
    :ivar feeder_call_ref: Call from which the interchange is starting
    :ivar original_fetcher_call_ref: Call to which the interchange was
        initially ending
    :ivar new_fetcher_call_ref: Call to which the interchange is now
        ending
    :ivar wait_for_feeder_until_date_time: Update time up to when the
        fetcher waits for the feeder (arriving vehicle). Not expressed
        anymore as duration since the waiting may have already started.
    """

    feeder_call_ref: DatedCallRef = field(
        metadata={
            "name": "FeederCallRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    original_fetcher_call_ref: DatedCallRef = field(
        metadata={
            "name": "OriginalFetcherCallRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    new_fetcher_call_ref: DatedCallRef | None = field(
        default=None,
        metadata={
            "name": "NewFetcherCallRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    wait_for_feeder_until_date_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "WaitForFeederUntilDateTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

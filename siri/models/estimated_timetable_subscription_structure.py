from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_subscription_structure import (
    AbstractSubscriptionStructure,
)
from siri.models.estimated_timetable_request_1 import (
    EstimatedTimetableRequest1,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableSubscriptionStructure(AbstractSubscriptionStructure):
    """
    Subscription Request for the Estimated Timetable Service.

    :ivar estimated_timetable_request:
    :ivar incremental_updates: Whether the producer should return the
        complete set of data, or only provide updates to the previously
        returned data i.e. changes to the expected deviation (delay or
        early time). Default is 'true'. If true only changes at the
        first stop will be returned and the client must interpolate the
        If false each subscription response will contain the full
        information as specified in this request (+(since SIRI 2.0)).
    :ivar change_before_updates: The amount of change to the arrival or
        departure time that can happen before an update is sent (i.e. if
        ChangeBeforeUpdate is set to 2 minutes, the subscriber will not
        be told that a timetable is changed by 30 seconds - an update
        will only be sent when the timetable is changed by at least
        least 2 minutes. (OPtional from SIRI 2.0)
    :ivar skip_recorded_call_updates: Indicates whether actual
        arrival-/departure times should be delivered as incremental
        updates, i.e. whether RECORDED CALL updates are transmitted
        immediately after an event occurs. (since SIRI 2.1)

        - 'false': Specifies that the data producer should transmit
          RECORDED CALL data, in particular actual arrival-/departure
          information as an incremental update immediately after an
          event occurs (with hysteresis taken into account) as is
          generally the case. The server will automatically proceed with
          'false' if capability is not supported.
        - 'true': Can be requested if the data traffic is to be reduced
          and an immediate transmissions is not required in any of the
          consumer systems. 'true' specifies that the data producer
          should skip RECORDED CALL updates (if capability is supported
          after all), i.e., deliver them with the next update instead.
        - No specification: Default value 'false' applies (don't skip
          updates of recorded data).
    :ivar include_only_recorded_call_updates: Indicates whether ONLY
        actual arrival-/departure times should be delivered. In other
        words, whether all updates related to ESTIMATED CALL should be
        skipped. (since SIRI 2.1)

        - 'false': Specifies that the data producer should transmit
          ESTIMATED and RECORDED CALL data as an incremental update
          immediately after an event occurs (with hysteresis taken into
          account) as is generally the case. The server will
          automatically proceed with 'false' if capability is not
          supported.
        - 'true': Can be requested if a consumer system is only
          interested in the actual times / recorded events because it
          only wants to check the performance for example. 'true'
          specifies that the data producer should only deliver RECORDED
          CALL updates and skip ESTIMATED CALL updates (if capability is
          supported after all), i.e., deliver ESTIMATED CALL updates
          only with the next RECORDED CALL update.
        - No specification: Default value 'false' applies (don't skip
          updates of estimated data).
    :ivar extensions:
    """

    estimated_timetable_request: EstimatedTimetableRequest1 = field(
        metadata={
            "name": "EstimatedTimetableRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    incremental_updates: bool | None = field(
        default=None,
        metadata={
            "name": "IncrementalUpdates",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    change_before_updates: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "ChangeBeforeUpdates",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    skip_recorded_call_updates: bool | None = field(
        default=None,
        metadata={
            "name": "SkipRecordedCallUpdates",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    include_only_recorded_call_updates: bool | None = field(
        default=None,
        metadata={
            "name": "IncludeOnlyRecordedCallUpdates",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_subscription_structure import (
    AbstractSubscriptionStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.production_timetable_request_1 import (
    ProductionTimetableRequest1,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetableSubscriptionStructure(AbstractSubscriptionStructure):
    """
    Subscription Request for Production Timetable Service.

    :ivar production_timetable_request:
    :ivar incremental_updates: Whether the producer should return the
        complete set of current data, or only provide updates to the
        last data returned, i.e. additions, modifications and deletions.
        If false each subscription response will contain the full
        information as specified in this request.
    :ivar extensions:
    """

    production_timetable_request: ProductionTimetableRequest1 = field(
        metadata={
            "name": "ProductionTimetableRequest",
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

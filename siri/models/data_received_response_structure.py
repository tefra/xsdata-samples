from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.consumer_response_endpoint_structure import (
    ConsumerResponseEndpointStructure,
)
from siri.models.data_received_payload_group_error_condition import (
    DataReceivedPayloadGroupErrorCondition,
)
from siri.models.status import Status

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DataReceivedResponseStructure(ConsumerResponseEndpointStructure):
    """
    Type for Data received Acknowledgement Response.

    :ivar status:
    :ivar error_condition: Description of any error or warning
        condition.
    """

    status: Status | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    error_condition: DataReceivedPayloadGroupErrorCondition | None = field(
        default=None,
        metadata={
            "name": "ErrorCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

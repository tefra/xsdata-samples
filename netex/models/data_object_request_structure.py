from __future__ import annotations

from dataclasses import dataclass, field

from .abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from .data_object_request_group_topics import DataObjectRequestGroupTopics
from .extensions_1 import Extensions1
from .network_frame_request_policy_structure import (
    NetworkFrameRequestPolicyStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DataObjectRequestStructure(AbstractFunctionalServiceRequestStructure):
    """
    Type for Service Request Type for one or more NeTEx Data Objects,.

    Attributes:
        topics: One or more filters applied to a Request, that specify
            the data to be included in output. Multiple filters are
            combined with AND.
        policy: Policies to apply when fetching data specified by
            Topics.
        extensions:
    """

    topics: DataObjectRequestGroupTopics = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    policy: NetworkFrameRequestPolicyStructure | None = field(
        default=None,
        metadata={
            "name": "Policy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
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

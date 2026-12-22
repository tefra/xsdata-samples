from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_capabilities_structure import (
    AbstractCapabilitiesStructure,
)
from siri.models.capability_request_policy_structure import (
    CapabilityRequestPolicyStructure,
)
from siri.models.general_message_capability_access_control_structure import (
    GeneralMessageCapabilityAccessControlStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageServiceCapabilitiesStructure(
    AbstractCapabilitiesStructure
):
    """
    Type for General Message Capabilities.

    :ivar topic_filtering: Filtering Capabilities.
    :ivar request_policy: Request Policy capabilities.
    :ivar access_control: Optional Access control capabilities.
    """

    topic_filtering: (
        GeneralMessageServiceCapabilitiesStructure.TopicFiltering | None
    ) = field(
        default=None,
        metadata={
            "name": "TopicFiltering",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_policy: CapabilityRequestPolicyStructure | None = field(
        default=None,
        metadata={
            "name": "RequestPolicy",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    access_control: GeneralMessageCapabilityAccessControlStructure | None = (
        field(
            default=None,
            metadata={
                "name": "AccessControl",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )

    @dataclass(kw_only=True)
    class TopicFiltering:
        """
        :ivar default_preview_interval: Default preview interval.
            Default is 60 minutes.
        :ivar filter_by_info_channel: Whether results can be filtered by
            InfoChannel, departures. Default is 'true'.
        """

        default_preview_interval: XmlDuration = field(
            default=XmlDuration("PT60M"),
            metadata={
                "name": "DefaultPreviewInterval",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_inclusive": XmlDuration("PT0S"),
            },
        )
        filter_by_info_channel: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByInfoChannel",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )

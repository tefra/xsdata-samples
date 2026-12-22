from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_capabilities_structure import (
    AbstractCapabilitiesStructure,
)
from siri.models.capability_request_policy_structure import (
    CapabilityRequestPolicyStructure,
)
from siri.models.capability_subscription_policy_structure import (
    CapabilitySubscriptionPolicyStructure,
)
from siri.models.connection_capability_access_control_structure import (
    ConnectionCapabilityAccessControlStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.filter_by_line_ref import FilterByLineRef
from siri.models.filter_by_operator_ref import FilterByOperatorRef
from siri.models.filter_by_product_category_ref import (
    FilterByProductCategoryRef,
)
from siri.models.filter_by_stop_point_ref import FilterByStopPointRef
from siri.models.filter_by_vehicle_mode import FilterByVehicleMode

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableServiceCapabilitiesStructure(
    AbstractCapabilitiesStructure
):
    """
    Type for Estimated Timetable Capabilities.

    :ivar topic_filtering: Filtering Capabilities.
    :ivar request_policy: Request Policy capabilities.
    :ivar subscription_policy: Subscription Policy capabilities.
    :ivar access_control: Optional Access control capabilities.
    :ivar extensions:
    """

    topic_filtering: (
        EstimatedTimetableServiceCapabilitiesStructure.TopicFiltering | None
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
    subscription_policy: CapabilitySubscriptionPolicyStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriptionPolicy",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    access_control: ConnectionCapabilityAccessControlStructure | None = field(
        default=None,
        metadata={
            "name": "AccessControl",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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

    @dataclass(kw_only=True)
    class TopicFiltering:
        """
        :ivar default_preview_interval: Preview interval available for
            estimations.
        :ivar filter_by_operator_ref:
        :ivar filter_by_line_ref:
        :ivar filter_by_vehicle_mode:
        :ivar filter_by_product_category_ref:
        :ivar filter_by_stop_point_ref:
        :ivar filter_by_version_ref: Whether results can be filtered by
            TIMETABLE VERSION Default is 'true'.
        """

        default_preview_interval: XmlDuration | None = field(
            default=None,
            metadata={
                "name": "DefaultPreviewInterval",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_inclusive": XmlDuration("PT0S"),
            },
        )
        filter_by_operator_ref: FilterByOperatorRef = field(
            metadata={
                "name": "FilterByOperatorRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
        filter_by_line_ref: FilterByLineRef = field(
            metadata={
                "name": "FilterByLineRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
        filter_by_vehicle_mode: FilterByVehicleMode | None = field(
            default=None,
            metadata={
                "name": "FilterByVehicleMode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        filter_by_product_category_ref: FilterByProductCategoryRef | None = (
            field(
                default=None,
                metadata={
                    "name": "FilterByProductCategoryRef",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
        )
        filter_by_stop_point_ref: FilterByStopPointRef | None = field(
            default=None,
            metadata={
                "name": "FilterByStopPointRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        filter_by_version_ref: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByVersionRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )

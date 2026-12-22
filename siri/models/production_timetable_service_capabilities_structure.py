from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_capabilities_structure import (
    AbstractCapabilitiesStructure,
)
from siri.models.capability_request_policy_structure import (
    CapabilityRequestPolicyStructure,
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
from siri.models.filter_by_validity_period import FilterByValidityPeriod
from siri.models.filter_by_vehicle_mode import FilterByVehicleMode

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetableServiceCapabilitiesStructure(
    AbstractCapabilitiesStructure
):
    """
    Type for ProductionTimetable Capabilities.

    :ivar topic_filtering: Filtering Capabilities.
    :ivar request_policy: Request Policy capabilities.
    :ivar subscription_policy: Subscription Policy capabilities.
    :ivar access_control: Optional Access control capabilities.
    :ivar extensions:
    """

    topic_filtering: (
        ProductionTimetableServiceCapabilitiesStructure.TopicFiltering | None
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
    subscription_policy: (
        ProductionTimetableServiceCapabilitiesStructure.SubscriptionPolicy
        | None
    ) = field(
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
        :ivar filter_by_validity_period:
        :ivar filter_by_operator_ref:
        :ivar filter_by_line_ref:
        :ivar filter_by_vehicle_mode:
        :ivar filter_by_product_category_ref:
        :ivar filter_by_stop_point_ref:
        :ivar filter_by_version_ref: Whether results can be filtered by
            TIMETABLE VERSION Default is 'true'.
        """

        filter_by_validity_period: FilterByValidityPeriod = field(
            metadata={
                "name": "FilterByValidityPeriod",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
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
        filter_by_version_ref: bool = field(
            default=True,
            metadata={
                "name": "FilterByVersionRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

    @dataclass(kw_only=True)
    class SubscriptionPolicy:
        """
        :ivar has_incremental_updates: Whether incremental updates can
            be specified for updates Default is ' true'.
        """

        has_incremental_updates: bool = field(
            default=True,
            metadata={
                "name": "HasIncrementalUpdates",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

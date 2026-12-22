from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_capabilities_structure import (
    AbstractCapabilitiesStructure,
)
from siri.models.capability_access_control_structure import (
    CapabilityAccessControlStructure,
)
from siri.models.capability_request_policy_structure import (
    CapabilityRequestPolicyStructure,
)
from siri.models.capability_subscription_policy_structure import (
    CapabilitySubscriptionPolicyStructure,
)
from siri.models.check_line_ref import CheckLineRef
from siri.models.check_operator_ref import CheckOperatorRef
from siri.models.extensions_1 import Extensions1
from siri.models.filter_by_connection_link_ref import FilterByConnectionLinkRef
from siri.models.filter_by_facility_ref import FilterByFacilityRef
from siri.models.filter_by_interchange_ref import FilterByInterchangeRef
from siri.models.filter_by_line_ref import FilterByLineRef
from siri.models.filter_by_stop_point_ref import FilterByStopPointRef
from siri.models.filter_by_vehicle_journey_ref import FilterByVehicleJourneyRef
from siri.models.filter_by_vehicle_ref import FilterByVehicleRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringServiceCapabilitiesStructure(
    AbstractCapabilitiesStructure
):
    """
    Type for Vehicle Monitoring Capabilities.

    :ivar topic_filtering: Filtering Capabilities.
    :ivar request_policy: Request Policy capabilities.
    :ivar subscription_policy: Subscription Policy capabilities.
    :ivar access_control: Optional Access control capabilities.
    :ivar response_features: Optional Response capabilities.
    :ivar extensions:
    """

    topic_filtering: (
        FacilityMonitoringServiceCapabilitiesStructure.TopicFiltering | None
    ) = field(
        default=None,
        metadata={
            "name": "TopicFiltering",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_policy: (
        FacilityMonitoringServiceCapabilitiesStructure.RequestPolicy | None
    ) = field(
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
    access_control: (
        FacilityMonitoringServiceCapabilitiesStructure.AccessControl | None
    ) = field(
        default=None,
        metadata={
            "name": "AccessControl",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    response_features: (
        FacilityMonitoringServiceCapabilitiesStructure.ResponseFeatures | None
    ) = field(
        default=None,
        metadata={
            "name": "ResponseFeatures",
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
        :ivar default_preview_interval: Default preview interval.
            Default is 60 minutes.
        :ivar filter_by_facility_ref:
        :ivar filter_by_location_ref: Whether results can be filtered by
            location. Fixed as 'true'.
        :ivar filter_by_vehicle_ref:
        :ivar filter_by_line_ref:
        :ivar filter_by_stop_point_ref:
        :ivar filter_by_vehicle_journey_ref:
        :ivar filter_by_connection_link_ref:
        :ivar filter_by_interchange_ref:
        :ivar filter_by_specific_need: Whether results can be filtered
            by Specific Needs. Default is 'true'.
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
        filter_by_facility_ref: FilterByFacilityRef = field(
            metadata={
                "name": "FilterByFacilityRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
        filter_by_location_ref: bool = field(
            init=False,
            default=True,
            metadata={
                "name": "FilterByLocationRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        filter_by_vehicle_ref: FilterByVehicleRef | None = field(
            default=None,
            metadata={
                "name": "FilterByVehicleRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        filter_by_line_ref: FilterByLineRef | None = field(
            default=None,
            metadata={
                "name": "FilterByLineRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        filter_by_stop_point_ref: FilterByStopPointRef | None = field(
            default=None,
            metadata={
                "name": "FilterByStopPointRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        filter_by_vehicle_journey_ref: FilterByVehicleJourneyRef | None = (
            field(
                default=None,
                metadata={
                    "name": "FilterByVehicleJourneyRef",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
        )
        filter_by_connection_link_ref: FilterByConnectionLinkRef | None = (
            field(
                default=None,
                metadata={
                    "name": "FilterByConnectionLinkRef",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
        )
        filter_by_interchange_ref: FilterByInterchangeRef | None = field(
            default=None,
            metadata={
                "name": "FilterByInterchangeRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        filter_by_specific_need: bool | None = field(
            default=None,
            metadata={
                "name": "FilterBySpecificNeed",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )

    @dataclass(kw_only=True)
    class RequestPolicy(CapabilityRequestPolicyStructure):
        """
        :ivar has_maximum_facility_status: Whether a maximum number of
            Facility Status to include can be specified. Default is
            'false'.
        """

        has_maximum_facility_status: bool | None = field(
            default=None,
            metadata={
                "name": "HasMaximumFacilityStatus",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )

    @dataclass(kw_only=True)
    class AccessControl(CapabilityAccessControlStructure):
        check_operator_ref: CheckOperatorRef | None = field(
            default=None,
            metadata={
                "name": "CheckOperatorRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        check_line_ref: CheckLineRef | None = field(
            default=None,
            metadata={
                "name": "CheckLineRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

    @dataclass(kw_only=True)
    class ResponseFeatures:
        """
        :ivar has_remedy: Whether result supports remedy information.
            Default is 'false'
        :ivar has_facility_location: Whether result supports facility
            location information. Default is 'true'.
        """

        has_remedy: bool | None = field(
            default=None,
            metadata={
                "name": "HasRemedy",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
        has_facility_location: bool | None = field(
            default=None,
            metadata={
                "name": "HasFacilityLocation",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )

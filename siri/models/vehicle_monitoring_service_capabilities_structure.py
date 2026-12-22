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
from siri.models.filter_by_direction_ref import FilterByDirectionRef
from siri.models.filter_by_line_ref import FilterByLineRef
from siri.models.filter_by_vehicle_ref import FilterByVehicleRef
from siri.models.vehicle_monitoring_detail_enumeration import (
    VehicleMonitoringDetailEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringServiceCapabilitiesStructure(
    AbstractCapabilitiesStructure
):
    """
    Type for Vehicle Monitoring Capabilities.

    :ivar topic_filtering: Topic Filtering Capabilities.
    :ivar request_policy: Request Policy capabilities.
    :ivar subscription_policy: Subscription Policy capabilities.
    :ivar access_control: Optional Access control capabilities.
    :ivar response_features: Optional Response capabilities.
    :ivar extensions:
    """

    topic_filtering: (
        VehicleMonitoringServiceCapabilitiesStructure.TopicFiltering | None
    ) = field(
        default=None,
        metadata={
            "name": "TopicFiltering",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_policy: (
        VehicleMonitoringServiceCapabilitiesStructure.RequestPolicy | None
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
        VehicleMonitoringServiceCapabilitiesStructure.AccessControl | None
    ) = field(
        default=None,
        metadata={
            "name": "AccessControl",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    response_features: (
        VehicleMonitoringServiceCapabilitiesStructure.ResponseFeatures | None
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
        :ivar filter_by_vehicle_monitoring_ref: Whether results can be
            filtered by Vehicle Monitoring Fixed as 'true'.
        :ivar filter_by_vehicle_ref:
        :ivar filter_by_line_ref:
        :ivar filter_by_direction_ref:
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
        filter_by_vehicle_monitoring_ref: bool = field(
            init=False,
            default=True,
            metadata={
                "name": "FilterByVehicleMonitoringRef",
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
        filter_by_direction_ref: FilterByDirectionRef | None = field(
            default=None,
            metadata={
                "name": "FilterByDirectionRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

    @dataclass(kw_only=True)
    class RequestPolicy(CapabilityRequestPolicyStructure):
        """
        :ivar has_detail_level: Whether Detail level filtering is
            supported. Default is ' false'.
        :ivar default_detail_level: Detail level. Default Normal.
        :ivar has_maximum_vehicles: Whether results can be limited to a
            maximum number. Default is 'true'.
        :ivar has_maximum_number_of_calls: If system can return detailed
            calling pattern, whether a number of calls to include can be
            specified. Default is 'false'. (since SIRI 2.0)
        :ivar has_number_of_onwards_calls: If system can return detailed
            calling pattern, whether a number of onwards calls to
            include can be specified. Default is 'false'. (since SIRI
            2.0)
        :ivar has_number_of_previous_calls: If system can return
            detailed calling pattern, whether a number of previous calls
            to include can be specified. Default is 'false'. (since SIRI
            2.0)
        """

        has_detail_level: bool | None = field(
            default=None,
            metadata={
                "name": "HasDetailLevel",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
        default_detail_level: VehicleMonitoringDetailEnumeration | None = (
            field(
                default=None,
                metadata={
                    "name": "DefaultDetailLevel",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "empty_value": "normal",
                },
            )
        )
        has_maximum_vehicles: bool | None = field(
            default=None,
            metadata={
                "name": "HasMaximumVehicles",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )
        has_maximum_number_of_calls: bool | None = field(
            default=None,
            metadata={
                "name": "HasMaximumNumberOfCalls",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
        has_number_of_onwards_calls: bool | None = field(
            default=None,
            metadata={
                "name": "HasNumberOfOnwardsCalls",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
        has_number_of_previous_calls: bool | None = field(
            default=None,
            metadata={
                "name": "HasNumberOfPreviousCalls",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )

    @dataclass(kw_only=True)
    class AccessControl(CapabilityAccessControlStructure):
        """
        :ivar check_operator_ref:
        :ivar check_line_ref:
        :ivar check_vehicle_monitoring_ref: If access control is
            supported, whether access control by monitoring point is
            supported. Default is 'true'.
        """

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
        check_vehicle_monitoring_ref: bool | None = field(
            default=None,
            metadata={
                "name": "CheckVehicleMonitoringRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )

    @dataclass(kw_only=True)
    class ResponseFeatures:
        """
        :ivar has_location: Whether result has location. Default is
            'true'.
        :ivar has_situations: Whether result supports SITUATION
            REFERENCESs. Default is 'false'. (since SIRI 2.0)
        """

        has_location: bool | None = field(
            default=None,
            metadata={
                "name": "HasLocation",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )
        has_situations: bool | None = field(
            default=None,
            metadata={
                "name": "HasSituations",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )

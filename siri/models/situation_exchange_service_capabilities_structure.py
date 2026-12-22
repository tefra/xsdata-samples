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
class SituationExchangeServiceCapabilitiesStructure(
    AbstractCapabilitiesStructure
):
    """
    Type for SItuation Exchange Service Capabilities.

    :ivar topic_filtering: Filtering Capabilities.
    :ivar request_policy: Request Policy capabilities.
    :ivar subscription_policy: Subscription Policy capabilities.
    :ivar access_control: Optional Access control capabilities.
    :ivar response_features: Optional Response capabilities.
    :ivar extensions:
    """

    topic_filtering: (
        SituationExchangeServiceCapabilitiesStructure.TopicFiltering | None
    ) = field(
        default=None,
        metadata={
            "name": "TopicFiltering",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_policy: (
        SituationExchangeServiceCapabilitiesStructure.RequestPolicy | None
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
        SituationExchangeServiceCapabilitiesStructure.AccessControl | None
    ) = field(
        default=None,
        metadata={
            "name": "AccessControl",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    response_features: object | None = field(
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
        :ivar filter_by_mode: Whether results can be filtered by MODE.
            Default is true. (since SIRI 2.0)
        :ivar filter_by_network_ref: Whether results can be filtered by
            NETWORKs. Default is 'true'. (since SIRI 2.0)
        :ivar filter_by_line_ref:
        :ivar filter_by_stop_point_ref:
        :ivar filter_by_stop_place_ref: Whether results can be filtered
            by STOP PLACE identifvier. Default is 'false'. (since SIRI
            2.0)
        :ivar filter_by_vehicle_journey_ref:
        :ivar filter_by_connection_link_ref:
        :ivar filter_by_interchange_ref:
        :ivar filter_by_specific_need: Whether results can be filtered
            by Specific Needs. Default is 'true'.
        :ivar filter_by_keyword: Whether results can be filtered by
            Keywords. Default is 'false'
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
        filter_by_facility_ref: FilterByFacilityRef | None = field(
            default=None,
            metadata={
                "name": "FilterByFacilityRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        filter_by_location_ref: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByLocationRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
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
        filter_by_mode: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByMode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        filter_by_network_ref: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByNetworkRef",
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
        filter_by_stop_place_ref: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByStopPlaceRef",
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
        filter_by_keyword: bool | None = field(
            default=None,
            metadata={
                "name": "FilterByKeyword",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "true",
            },
        )

    @dataclass(kw_only=True)
    class RequestPolicy(CapabilityRequestPolicyStructure):
        """
        :ivar has_maximum_number_of_situations: Whether a maximum number
            ofSITUATIONS to include can be specified. Default is
            'false'.
        """

        has_maximum_number_of_situations: bool | None = field(
            default=None,
            metadata={
                "name": "HasMaximumNumberOfSituations",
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

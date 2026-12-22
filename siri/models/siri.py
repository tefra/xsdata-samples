from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capabilities_request import CapabilitiesRequest
from siri.models.capabilities_response import CapabilitiesResponse
from siri.models.check_status_request_1 import CheckStatusRequest1
from siri.models.check_status_response import CheckStatusResponse
from siri.models.connection_links_delivery import ConnectionLinksDelivery
from siri.models.connection_links_request import ConnectionLinksRequest
from siri.models.data_ready_acknowledgement import DataReadyAcknowledgement
from siri.models.data_ready_notification import DataReadyNotification
from siri.models.data_received_acknowledgement import (
    DataReceivedAcknowledgement,
)
from siri.models.data_supply_request_1 import DataSupplyRequest1
from siri.models.extensions_1 import Extensions1
from siri.models.facility_delivery import FacilityDelivery
from siri.models.facility_request import FacilityRequest
from siri.models.heartbeat_notification import HeartbeatNotification
from siri.models.info_channel_delivery import InfoChannelDelivery
from siri.models.info_channel_request import InfoChannelRequest
from siri.models.lines_delivery import LinesDelivery
from siri.models.lines_request import LinesRequest
from siri.models.product_categories_delivery import ProductCategoriesDelivery
from siri.models.product_categories_request import ProductCategoriesRequest
from siri.models.service_delivery import ServiceDelivery
from siri.models.service_features_delivery import ServiceFeaturesDelivery
from siri.models.service_features_request import ServiceFeaturesRequest
from siri.models.service_request import ServiceRequest
from siri.models.stop_points_delivery import StopPointsDelivery
from siri.models.stop_points_request import StopPointsRequest
from siri.models.subscription_request_1 import SubscriptionRequest1
from siri.models.subscription_response import SubscriptionResponse
from siri.models.subscription_terminated_notification import (
    SubscriptionTerminatedNotification,
)
from siri.models.terminate_subscription_request import (
    TerminateSubscriptionRequest,
)
from siri.models.terminate_subscription_response import (
    TerminateSubscriptionResponse,
)
from siri.models.vehicle_features_delivery import VehicleFeaturesDelivery
from siri.models.vehicle_features_request import VehicleFeaturesRequest

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class Siri:
    """
    SIRI Service Interface for Real-time Operation.

    :ivar service_request:
    :ivar subscription_request:
    :ivar terminate_subscription_request:
    :ivar data_ready_notification:
    :ivar data_supply_request:
    :ivar check_status_request:
    :ivar heartbeat_notification:
    :ivar capabilities_request:
    :ivar stop_points_request:
    :ivar lines_request:
    :ivar service_features_request:
    :ivar product_categories_request:
    :ivar vehicle_features_request:
    :ivar info_channel_request:
    :ivar facility_request:
    :ivar connection_links_request:
    :ivar subscription_response:
    :ivar terminate_subscription_response:
    :ivar subscription_terminated_notification:
    :ivar data_ready_acknowledgement:
    :ivar service_delivery:
    :ivar data_received_acknowledgement:
    :ivar check_status_response:
    :ivar capabilities_response: Responses with the capabilities of an
        implementation. Answers a CapabilityRequest.
    :ivar stop_points_delivery:
    :ivar lines_delivery:
    :ivar product_categories_delivery:
    :ivar service_features_delivery:
    :ivar vehicle_features_delivery:
    :ivar info_channel_delivery:
    :ivar facility_delivery:
    :ivar connection_links_delivery:
    :ivar extensions:
    :ivar version:
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    service_request: ServiceRequest | None = field(
        default=None,
        metadata={
            "name": "ServiceRequest",
            "type": "Element",
        },
    )
    subscription_request: SubscriptionRequest1 | None = field(
        default=None,
        metadata={
            "name": "SubscriptionRequest",
            "type": "Element",
        },
    )
    terminate_subscription_request: TerminateSubscriptionRequest | None = (
        field(
            default=None,
            metadata={
                "name": "TerminateSubscriptionRequest",
                "type": "Element",
            },
        )
    )
    data_ready_notification: DataReadyNotification | None = field(
        default=None,
        metadata={
            "name": "DataReadyNotification",
            "type": "Element",
        },
    )
    data_supply_request: DataSupplyRequest1 | None = field(
        default=None,
        metadata={
            "name": "DataSupplyRequest",
            "type": "Element",
        },
    )
    check_status_request: CheckStatusRequest1 | None = field(
        default=None,
        metadata={
            "name": "CheckStatusRequest",
            "type": "Element",
        },
    )
    heartbeat_notification: HeartbeatNotification | None = field(
        default=None,
        metadata={
            "name": "HeartbeatNotification",
            "type": "Element",
        },
    )
    capabilities_request: CapabilitiesRequest | None = field(
        default=None,
        metadata={
            "name": "CapabilitiesRequest",
            "type": "Element",
        },
    )
    stop_points_request: StopPointsRequest | None = field(
        default=None,
        metadata={
            "name": "StopPointsRequest",
            "type": "Element",
        },
    )
    lines_request: LinesRequest | None = field(
        default=None,
        metadata={
            "name": "LinesRequest",
            "type": "Element",
        },
    )
    service_features_request: ServiceFeaturesRequest | None = field(
        default=None,
        metadata={
            "name": "ServiceFeaturesRequest",
            "type": "Element",
        },
    )
    product_categories_request: ProductCategoriesRequest | None = field(
        default=None,
        metadata={
            "name": "ProductCategoriesRequest",
            "type": "Element",
        },
    )
    vehicle_features_request: VehicleFeaturesRequest | None = field(
        default=None,
        metadata={
            "name": "VehicleFeaturesRequest",
            "type": "Element",
        },
    )
    info_channel_request: InfoChannelRequest | None = field(
        default=None,
        metadata={
            "name": "InfoChannelRequest",
            "type": "Element",
        },
    )
    facility_request: FacilityRequest | None = field(
        default=None,
        metadata={
            "name": "FacilityRequest",
            "type": "Element",
        },
    )
    connection_links_request: ConnectionLinksRequest | None = field(
        default=None,
        metadata={
            "name": "ConnectionLinksRequest",
            "type": "Element",
        },
    )
    subscription_response: SubscriptionResponse | None = field(
        default=None,
        metadata={
            "name": "SubscriptionResponse",
            "type": "Element",
        },
    )
    terminate_subscription_response: TerminateSubscriptionResponse | None = (
        field(
            default=None,
            metadata={
                "name": "TerminateSubscriptionResponse",
                "type": "Element",
            },
        )
    )
    subscription_terminated_notification: (
        SubscriptionTerminatedNotification | None
    ) = field(
        default=None,
        metadata={
            "name": "SubscriptionTerminatedNotification",
            "type": "Element",
        },
    )
    data_ready_acknowledgement: DataReadyAcknowledgement | None = field(
        default=None,
        metadata={
            "name": "DataReadyAcknowledgement",
            "type": "Element",
        },
    )
    service_delivery: ServiceDelivery | None = field(
        default=None,
        metadata={
            "name": "ServiceDelivery",
            "type": "Element",
        },
    )
    data_received_acknowledgement: DataReceivedAcknowledgement | None = field(
        default=None,
        metadata={
            "name": "DataReceivedAcknowledgement",
            "type": "Element",
        },
    )
    check_status_response: CheckStatusResponse | None = field(
        default=None,
        metadata={
            "name": "CheckStatusResponse",
            "type": "Element",
        },
    )
    capabilities_response: CapabilitiesResponse | None = field(
        default=None,
        metadata={
            "name": "CapabilitiesResponse",
            "type": "Element",
        },
    )
    stop_points_delivery: StopPointsDelivery | None = field(
        default=None,
        metadata={
            "name": "StopPointsDelivery",
            "type": "Element",
        },
    )
    lines_delivery: LinesDelivery | None = field(
        default=None,
        metadata={
            "name": "LinesDelivery",
            "type": "Element",
        },
    )
    product_categories_delivery: ProductCategoriesDelivery | None = field(
        default=None,
        metadata={
            "name": "ProductCategoriesDelivery",
            "type": "Element",
        },
    )
    service_features_delivery: ServiceFeaturesDelivery | None = field(
        default=None,
        metadata={
            "name": "ServiceFeaturesDelivery",
            "type": "Element",
        },
    )
    vehicle_features_delivery: VehicleFeaturesDelivery | None = field(
        default=None,
        metadata={
            "name": "VehicleFeaturesDelivery",
            "type": "Element",
        },
    )
    info_channel_delivery: InfoChannelDelivery | None = field(
        default=None,
        metadata={
            "name": "InfoChannelDelivery",
            "type": "Element",
        },
    )
    facility_delivery: FacilityDelivery | None = field(
        default=None,
        metadata={
            "name": "FacilityDelivery",
            "type": "Element",
        },
    )
    connection_links_delivery: ConnectionLinksDelivery | None = field(
        default=None,
        metadata={
            "name": "ConnectionLinksDelivery",
            "type": "Element",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )

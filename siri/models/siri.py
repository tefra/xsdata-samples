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
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    choice: (
        ServiceRequest
        | SubscriptionRequest1
        | TerminateSubscriptionRequest
        | DataReadyNotification
        | DataSupplyRequest1
        | CheckStatusRequest1
        | HeartbeatNotification
        | CapabilitiesRequest
        | StopPointsRequest
        | LinesRequest
        | ServiceFeaturesRequest
        | ProductCategoriesRequest
        | VehicleFeaturesRequest
        | InfoChannelRequest
        | FacilityRequest
        | ConnectionLinksRequest
        | SubscriptionResponse
        | TerminateSubscriptionResponse
        | SubscriptionTerminatedNotification
        | DataReadyAcknowledgement
        | ServiceDelivery
        | DataReceivedAcknowledgement
        | CheckStatusResponse
        | CapabilitiesResponse
        | StopPointsDelivery
        | LinesDelivery
        | ProductCategoriesDelivery
        | ServiceFeaturesDelivery
        | VehicleFeaturesDelivery
        | InfoChannelDelivery
        | FacilityDelivery
        | ConnectionLinksDelivery
        | Extensions1
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ServiceRequest",
                    "type": ServiceRequest,
                },
                {
                    "name": "SubscriptionRequest",
                    "type": SubscriptionRequest1,
                },
                {
                    "name": "TerminateSubscriptionRequest",
                    "type": TerminateSubscriptionRequest,
                },
                {
                    "name": "DataReadyNotification",
                    "type": DataReadyNotification,
                },
                {
                    "name": "DataSupplyRequest",
                    "type": DataSupplyRequest1,
                },
                {
                    "name": "CheckStatusRequest",
                    "type": CheckStatusRequest1,
                },
                {
                    "name": "HeartbeatNotification",
                    "type": HeartbeatNotification,
                },
                {
                    "name": "CapabilitiesRequest",
                    "type": CapabilitiesRequest,
                },
                {
                    "name": "StopPointsRequest",
                    "type": StopPointsRequest,
                },
                {
                    "name": "LinesRequest",
                    "type": LinesRequest,
                },
                {
                    "name": "ServiceFeaturesRequest",
                    "type": ServiceFeaturesRequest,
                },
                {
                    "name": "ProductCategoriesRequest",
                    "type": ProductCategoriesRequest,
                },
                {
                    "name": "VehicleFeaturesRequest",
                    "type": VehicleFeaturesRequest,
                },
                {
                    "name": "InfoChannelRequest",
                    "type": InfoChannelRequest,
                },
                {
                    "name": "FacilityRequest",
                    "type": FacilityRequest,
                },
                {
                    "name": "ConnectionLinksRequest",
                    "type": ConnectionLinksRequest,
                },
                {
                    "name": "SubscriptionResponse",
                    "type": SubscriptionResponse,
                },
                {
                    "name": "TerminateSubscriptionResponse",
                    "type": TerminateSubscriptionResponse,
                },
                {
                    "name": "SubscriptionTerminatedNotification",
                    "type": SubscriptionTerminatedNotification,
                },
                {
                    "name": "DataReadyAcknowledgement",
                    "type": DataReadyAcknowledgement,
                },
                {
                    "name": "ServiceDelivery",
                    "type": ServiceDelivery,
                },
                {
                    "name": "DataReceivedAcknowledgement",
                    "type": DataReceivedAcknowledgement,
                },
                {
                    "name": "CheckStatusResponse",
                    "type": CheckStatusResponse,
                },
                {
                    "name": "CapabilitiesResponse",
                    "type": CapabilitiesResponse,
                },
                {
                    "name": "StopPointsDelivery",
                    "type": StopPointsDelivery,
                },
                {
                    "name": "LinesDelivery",
                    "type": LinesDelivery,
                },
                {
                    "name": "ProductCategoriesDelivery",
                    "type": ProductCategoriesDelivery,
                },
                {
                    "name": "ServiceFeaturesDelivery",
                    "type": ServiceFeaturesDelivery,
                },
                {
                    "name": "VehicleFeaturesDelivery",
                    "type": VehicleFeaturesDelivery,
                },
                {
                    "name": "InfoChannelDelivery",
                    "type": InfoChannelDelivery,
                },
                {
                    "name": "FacilityDelivery",
                    "type": FacilityDelivery,
                },
                {
                    "name": "ConnectionLinksDelivery",
                    "type": ConnectionLinksDelivery,
                },
                {
                    "name": "Extensions",
                    "type": Extensions1,
                },
            ),
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .data_name_spaces_structure import DataNameSpacesStructure
from .delivery_method_enumeration import DeliveryMethodEnumeration
from .empty_type_1 import EmptyType1
from .predictors_enumeration import PredictorsEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceRequestContextStructure:
    """
    Configurable context for requests.

    Intended Primarily as a documentation mechanism.

    Attributes:
        check_status_address: Address to which CheckStatus requests are
            to be sent.
        subscribe_address: Address to which subscription requests are to
            be sent.
        manage_subscription_address: Address to which subscription
            requests are to be sent. If absent, same as
            SubscribeAddress.
        get_data_address: Address to which requests are to return data.
        status_response_address: Address to which CheckStatus responses
            and heartbeats are to be sent. If absent, same as
            SubscriberAddress.
        subscriber_address: Address to which subscription responses are
            to be sent.
        notify_address: Address to which notifcations requests are to be
            sent. If absent, same as SubscriberAddress.
        consumer_address: Address to which data is to be sent. If
            absent, same as NotifyAddress.
        data_name_spaces: Default names pace used to scope data
            identifiers.
        language: Preferred language in which to return text values.
        wgs_decimal_degrees_or_gml_coordinate_format:
        distance_units: Units for Distance Type. Default is metres.
            +SIRI v2.0
        velocity_units: Units for Distance Type. Default is metres per
            second. +SIRI v2.0
        data_horizon: Maximum data horizon for requests.
        request_timeout: Timeout for requests. [Should this be separate
            for each type?]
        delivery_method: Whether Delivery is fetched or retrieved.
        multipart_despatch: Whether multi-part delivery is allowed, i.e.
            the breaking up of updates into more than one delivery
            messages with a MoreData flag,
        confirm_delivery: Whether Consumers should issue an
            acknowledgement on successful receipt of a delivery. Default
            is ' false'.
        maximimum_number_of_subscriptions: Maximum Number of
            subscriptions that can be sustained by the subscriber. If
            absent no limit.
        allowed_predictors: Who may make a prediction.
        prediction_function: Name of prediction method used.
    """

    check_status_address: str | None = field(
        default=None,
        metadata={
            "name": "CheckStatusAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    subscribe_address: str | None = field(
        default=None,
        metadata={
            "name": "SubscribeAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    manage_subscription_address: str | None = field(
        default=None,
        metadata={
            "name": "ManageSubscriptionAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    get_data_address: str | None = field(
        default=None,
        metadata={
            "name": "GetDataAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    status_response_address: str | None = field(
        default=None,
        metadata={
            "name": "StatusResponseAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    subscriber_address: str | None = field(
        default=None,
        metadata={
            "name": "SubscriberAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    notify_address: str | None = field(
        default=None,
        metadata={
            "name": "NotifyAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    consumer_address: str | None = field(
        default=None,
        metadata={
            "name": "ConsumerAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    data_name_spaces: DataNameSpacesStructure | None = field(
        default=None,
        metadata={
            "name": "DataNameSpaces",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    language: str | None = field(
        default=None,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "en",
        },
    )
    wgs_decimal_degrees_or_gml_coordinate_format: EmptyType1 | str | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "WgsDecimalDegrees",
                        "type": EmptyType1,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "GmlCoordinateFormat",
                        "type": str,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            },
        )
    )
    distance_units: str | None = field(
        default=None,
        metadata={
            "name": "DistanceUnits",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    velocity_units: str | None = field(
        default=None,
        metadata={
            "name": "VelocityUnits",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    data_horizon: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "DataHorizon",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    request_timeout: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "RequestTimeout",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    delivery_method: DeliveryMethodEnumeration | None = field(
        default=None,
        metadata={
            "name": "DeliveryMethod",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "direct",
        },
    )
    multipart_despatch: bool | None = field(
        default=None,
        metadata={
            "name": "MultipartDespatch",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    confirm_delivery: bool | None = field(
        default=None,
        metadata={
            "name": "ConfirmDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    maximimum_number_of_subscriptions: int | None = field(
        default=None,
        metadata={
            "name": "MaximimumNumberOfSubscriptions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    allowed_predictors: PredictorsEnumeration | None = field(
        default=None,
        metadata={
            "name": "AllowedPredictors",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "anyone",
        },
    )
    prediction_function: str | None = field(
        default=None,
        metadata={
            "name": "PredictionFunction",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .capability_not_supported_error import CapabilityNotSupportedError
from .data_object_delivery import DataObjectDelivery
from .error_description_structure import ErrorDescriptionStructure
from .other_error import OtherError
from .producer_response_structure import ProducerResponseStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceDeliveryStructure(ProducerResponseStructure):
    """
    Type for SIRI Service Delivery.

    Attributes:
        status: Whether the complerte request could be processed
            successfully or not. Default is 'true'. If any of the
            individual requests within the delivery failed, should be
            set to ' false'.
        error_condition: Description of any error or warning conditions
            that appluy to the overall request. More Specific error
            conditions should be included on each request that fails.
        more_data: Whether there is a further delvery message with more
            current updates that follows this one. Default is 'false'.
        data_object_delivery:
        srs_name: Default gml coordinate format for eny location
            elements in response; applies if Coordinates element is used
            to specify points. May be overridden on individual points.
    """

    status: bool | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    error_condition: ServiceDeliveryStructure.ErrorCondition | None = field(
        default=None,
        metadata={
            "name": "ErrorCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    more_data: bool | None = field(
        default=None,
        metadata={
            "name": "MoreData",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    data_object_delivery: Sequence[DataObjectDelivery] = field(
        default_factory=list,
        metadata={
            "name": "DataObjectDelivery",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
    srs_name: str | None = field(
        default=None,
        metadata={
            "name": "srsName",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class ErrorCondition:
        """
        Attributes:
            capability_not_supported_error_or_other_error:
            description: Text description of error.
        """

        capability_not_supported_error_or_other_error: (
            CapabilityNotSupportedError | OtherError
        ) = field(
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "CapabilityNotSupportedError",
                        "type": CapabilityNotSupportedError,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "OtherError",
                        "type": OtherError,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            }
        )
        description: ErrorDescriptionStructure | None = field(
            default=None,
            metadata={
                "name": "Description",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

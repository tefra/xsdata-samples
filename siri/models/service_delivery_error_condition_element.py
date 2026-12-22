from __future__ import annotations

from dataclasses import dataclass

from siri.models.service_delivery_error_condition_structure import (
    ServiceDeliveryErrorConditionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceDeliveryErrorConditionElement(
    ServiceDeliveryErrorConditionStructure
):
    """
    Element from an error condition for use in WSDL.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

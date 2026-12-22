from __future__ import annotations

from dataclasses import dataclass

from siri.models.service_exception_structure import ServiceExceptionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceException(ServiceExceptionStructure):
    """
    Exceptions to service availability for all or some services SIRI 2.0.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

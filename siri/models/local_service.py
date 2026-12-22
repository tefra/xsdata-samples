from __future__ import annotations

from dataclasses import dataclass

from siri.models.local_service_structure import LocalServiceStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class LocalService(LocalServiceStructure):
    """
    LOCAL SERVICE.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/ifopt"

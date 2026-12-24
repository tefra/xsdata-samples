from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_extension_type import AbstractExtensionType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractDirectFlightSegmentExtension(AbstractExtensionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"

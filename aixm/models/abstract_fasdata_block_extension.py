from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_extension_type import AbstractExtensionType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractFasdataBlockExtension(AbstractExtensionType):
    class Meta:
        name = "AbstractFASDataBlockExtension"
        namespace = "http://www.aixm.aero/schema/5.1.1"

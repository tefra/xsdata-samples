from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_extension_type import AbstractExtensionType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractCheckpointInsextension(AbstractExtensionType):
    class Meta:
        name = "AbstractCheckpointINSExtension"
        namespace = "http://www.aixm.aero/schema/5.1.1"

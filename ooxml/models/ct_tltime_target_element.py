from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_embedded_wavaudio_file import CtEmbeddedWavaudioFile
from ooxml.models.ct_empty_2 import CtEmpty2
from ooxml.models.ct_tlshape_target_element import CtTlshapeTargetElement
from ooxml.models.ct_tlsub_shape_id import CtTlsubShapeId

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTltimeTargetElement:
    class Meta:
        name = "CT_TLTimeTargetElement"

    choice: (
        CtEmpty2
        | CtEmbeddedWavaudioFile
        | CtTlshapeTargetElement
        | CtTlsubShapeId
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "sldTgt",
                    "type": CtEmpty2,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "sndTgt",
                    "type": CtEmbeddedWavaudioFile,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "spTgt",
                    "type": CtTlshapeTargetElement,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "inkTgt",
                    "type": CtTlsubShapeId,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        }
    )

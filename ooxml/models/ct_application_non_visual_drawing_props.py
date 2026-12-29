from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_audio_cd import CtAudioCd
from ooxml.models.ct_audio_file import CtAudioFile
from ooxml.models.ct_customer_data_list import CtCustomerDataList
from ooxml.models.ct_embedded_wavaudio_file import CtEmbeddedWavaudioFile
from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_placeholder_2 import CtPlaceholder2
from ooxml.models.ct_quick_time_file import CtQuickTimeFile
from ooxml.models.ct_video_file import CtVideoFile

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtApplicationNonVisualDrawingProps:
    class Meta:
        name = "CT_ApplicationNonVisualDrawingProps"

    ph: CtPlaceholder2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    choice: (
        CtAudioCd
        | CtEmbeddedWavaudioFile
        | CtAudioFile
        | CtVideoFile
        | CtQuickTimeFile
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "audioCd",
                    "type": CtAudioCd,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "wavAudioFile",
                    "type": CtEmbeddedWavaudioFile,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "audioFile",
                    "type": CtAudioFile,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "videoFile",
                    "type": CtVideoFile,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "quickTimeFile",
                    "type": CtQuickTimeFile,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    cust_data_lst: CtCustomerDataList | None = field(
        default=None,
        metadata={
            "name": "custDataLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    is_photo: bool = field(
        default=False,
        metadata={
            "name": "isPhoto",
            "type": "Attribute",
        },
    )
    user_drawn: bool = field(
        default=False,
        metadata={
            "name": "userDrawn",
            "type": "Attribute",
        },
    )

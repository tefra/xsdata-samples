from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.code_type import CodeType
from aixm.models.range_parameters import RangeParameters

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class FileType:
    range_parameters: RangeParameters = field(
        metadata={
            "name": "rangeParameters",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    file_name_or_file_reference: FileType.FileName | FileType.FileReference = (
        field(
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "fileName",
                        "type": ForwardRef("FileType.FileName"),
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "fileReference",
                        "type": ForwardRef("FileType.FileReference"),
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                ),
            }
        )
    )
    file_structure: CodeType = field(
        metadata={
            "name": "fileStructure",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    mime_type: str | None = field(
        default=None,
        metadata={
            "name": "mimeType",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    compression: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )

    @dataclass(kw_only=True)
    class FileName:
        value: str = field()

    @dataclass(kw_only=True)
    class FileReference:
        value: str = field()

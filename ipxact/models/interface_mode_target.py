from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.file_set_ref import FileSetRef
from ipxact.models.memory_map_ref import MemoryMapRef
from ipxact.models.transparent_bridge import TransparentBridge

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class InterfaceModeTarget:
    """
    :ivar memory_map_ref_or_transparent_bridge:
    :ivar file_set_ref_group: This reference is used to point the
        filesets that are associated with this target port.

        Depending on the target port function, there may be completely
        different software drivers associated with the different ports.
    """

    class Meta:
        global_type = False

    memory_map_ref_or_transparent_bridge: list[
        MemoryMapRef | TransparentBridge
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "memoryMapRef",
                    "type": MemoryMapRef,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
                {
                    "name": "transparentBridge",
                    "type": TransparentBridge,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
            ),
        },
    )
    file_set_ref_group: list[InterfaceModeTarget.FileSetRefGroup] = field(
        default_factory=list,
        metadata={
            "name": "fileSetRefGroup",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )

    @dataclass(kw_only=True)
    class FileSetRefGroup:
        """
        :ivar group: Abritray name assigned to the collections of
            fileSets.
        :ivar file_set_ref:
        :ivar id:
        """

        group: str | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            },
        )
        file_set_ref: list[FileSetRef] = field(
            default_factory=list,
            metadata={
                "name": "fileSetRef",
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            },
        )
        id: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.w3.org/XML/1998/namespace",
                "id": True,
            },
        )

from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDataBinding2:
    class Meta:
        name = "CT_DataBinding"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    data_binding_name: str | None = field(
        default=None,
        metadata={
            "name": "DataBindingName",
            "type": "Attribute",
        },
    )
    file_binding: bool | None = field(
        default=None,
        metadata={
            "name": "FileBinding",
            "type": "Attribute",
        },
    )
    connection_id: int | None = field(
        default=None,
        metadata={
            "name": "ConnectionID",
            "type": "Attribute",
        },
    )
    file_binding_name: str | None = field(
        default=None,
        metadata={
            "name": "FileBindingName",
            "type": "Attribute",
        },
    )
    data_binding_load_mode: int = field(
        metadata={
            "name": "DataBindingLoadMode",
            "type": "Attribute",
        }
    )

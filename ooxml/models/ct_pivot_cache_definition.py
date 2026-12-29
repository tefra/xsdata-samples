from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ooxml.models.ct_cache_fields import CtCacheFields
from ooxml.models.ct_cache_hierarchies import CtCacheHierarchies
from ooxml.models.ct_cache_source import CtCacheSource
from ooxml.models.ct_calculated_items import CtCalculatedItems
from ooxml.models.ct_calculated_members import CtCalculatedMembers
from ooxml.models.ct_dimensions import CtDimensions
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_measure_dimension_maps import CtMeasureDimensionMaps
from ooxml.models.ct_measure_groups import CtMeasureGroups
from ooxml.models.ct_pcdkpis import CtPcdkpis
from ooxml.models.ct_tuple_cache import CtTupleCache

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotCacheDefinition:
    class Meta:
        name = "CT_PivotCacheDefinition"

    cache_source: CtCacheSource = field(
        metadata={
            "name": "cacheSource",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    cache_fields: CtCacheFields = field(
        metadata={
            "name": "cacheFields",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    cache_hierarchies: CtCacheHierarchies | None = field(
        default=None,
        metadata={
            "name": "cacheHierarchies",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    kpis: CtPcdkpis | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    tuple_cache: CtTupleCache | None = field(
        default=None,
        metadata={
            "name": "tupleCache",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    calculated_items: CtCalculatedItems | None = field(
        default=None,
        metadata={
            "name": "calculatedItems",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    calculated_members: CtCalculatedMembers | None = field(
        default=None,
        metadata={
            "name": "calculatedMembers",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    dimensions: CtDimensions | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    measure_groups: CtMeasureGroups | None = field(
        default=None,
        metadata={
            "name": "measureGroups",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    maps: CtMeasureDimensionMaps | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    invalid: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    save_data: bool = field(
        default=True,
        metadata={
            "name": "saveData",
            "type": "Attribute",
        },
    )
    refresh_on_load: bool = field(
        default=False,
        metadata={
            "name": "refreshOnLoad",
            "type": "Attribute",
        },
    )
    optimize_memory: bool = field(
        default=False,
        metadata={
            "name": "optimizeMemory",
            "type": "Attribute",
        },
    )
    enable_refresh: bool = field(
        default=True,
        metadata={
            "name": "enableRefresh",
            "type": "Attribute",
        },
    )
    refreshed_by: str | None = field(
        default=None,
        metadata={
            "name": "refreshedBy",
            "type": "Attribute",
        },
    )
    refreshed_date: float | None = field(
        default=None,
        metadata={
            "name": "refreshedDate",
            "type": "Attribute",
        },
    )
    refreshed_date_iso: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "refreshedDateIso",
            "type": "Attribute",
        },
    )
    background_query: bool = field(
        default=False,
        metadata={
            "name": "backgroundQuery",
            "type": "Attribute",
        },
    )
    missing_items_limit: int | None = field(
        default=None,
        metadata={
            "name": "missingItemsLimit",
            "type": "Attribute",
        },
    )
    created_version: int = field(
        default=0,
        metadata={
            "name": "createdVersion",
            "type": "Attribute",
        },
    )
    refreshed_version: int = field(
        default=0,
        metadata={
            "name": "refreshedVersion",
            "type": "Attribute",
        },
    )
    min_refreshable_version: int = field(
        default=0,
        metadata={
            "name": "minRefreshableVersion",
            "type": "Attribute",
        },
    )
    record_count: int | None = field(
        default=None,
        metadata={
            "name": "recordCount",
            "type": "Attribute",
        },
    )
    upgrade_on_refresh: bool = field(
        default=False,
        metadata={
            "name": "upgradeOnRefresh",
            "type": "Attribute",
        },
    )
    tuple_cache_attribute: bool = field(
        default=False,
        metadata={
            "name": "tupleCache",
            "type": "Attribute",
        },
    )
    support_subquery: bool = field(
        default=False,
        metadata={
            "name": "supportSubquery",
            "type": "Attribute",
        },
    )
    support_advanced_drill: bool = field(
        default=False,
        metadata={
            "name": "supportAdvancedDrill",
            "type": "Attribute",
        },
    )

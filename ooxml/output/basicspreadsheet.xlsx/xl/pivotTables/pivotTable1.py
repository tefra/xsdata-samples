from ooxml.models.ct_col_fields import CtColFields
from ooxml.models.ct_col_items import CtColItems
from ooxml.models.ct_data_field import CtDataField
from ooxml.models.ct_data_fields import CtDataFields
from ooxml.models.ct_field import CtField
from ooxml.models.ct_i import CtI
from ooxml.models.ct_item import CtItem
from ooxml.models.ct_items import CtItems
from ooxml.models.ct_location import CtLocation
from ooxml.models.ct_pivot_field import CtPivotField
from ooxml.models.ct_pivot_fields import CtPivotFields
from ooxml.models.ct_pivot_table_style import CtPivotTableStyle
from ooxml.models.ct_row_fields import CtRowFields
from ooxml.models.ct_row_items import CtRowItems
from ooxml.models.ct_x import CtX
from ooxml.models.pivot_table_definition import PivotTableDefinition
from ooxml.models.st_axis import StAxis
from ooxml.models.st_item_type import StItemType


obj = PivotTableDefinition(
    location=CtLocation(
        ref='F38:H43',
        first_header_row=1,
        first_data_row=2,
        first_data_col=1
    ),
    pivot_fields=CtPivotFields(
        pivot_field=[
            CtPivotField(
                data_field=True,
                show_all=False
            ),
            CtPivotField(
                items=CtItems(
                    item=[
                        CtItem(
                            x=0
                        ),
                        CtItem(
                            x=1
                        ),
                        CtItem(
                            x=2
                        ),
                        CtItem(
                            t=StItemType.DEFAULT
                        ),
                    ],
                    count=4
                ),
                axis=StAxis.AXIS_ROW,
                show_all=False
            ),
            CtPivotField(
                data_field=True,
                show_all=False
            ),
        ],
        count=3
    ),
    row_fields=CtRowFields(
        field_value=[
            CtField(
                x=1
            ),
        ],
        count=1
    ),
    row_items=CtRowItems(
        i=[
            CtI(
                x=[
                    CtX(

                    ),
                ]
            ),
            CtI(
                x=[
                    CtX(
                        v=1
                    ),
                ]
            ),
            CtI(
                x=[
                    CtX(
                        v=2
                    ),
                ]
            ),
            CtI(
                x=[
                    CtX(

                    ),
                ],
                t=StItemType.GRAND
            ),
        ],
        count=4
    ),
    col_fields=CtColFields(
        field_value=[
            CtField(
                x=-2
            ),
        ],
        count=1
    ),
    col_items=CtColItems(
        i=[
            CtI(
                x=[
                    CtX(

                    ),
                ]
            ),
            CtI(
                x=[
                    CtX(
                        v=1
                    ),
                ],
                i=1
            ),
        ],
        count=2
    ),
    data_fields=CtDataFields(
        data_field=[
            CtDataField(
                name='Sum of a',
                fld=0,
                base_field=0,
                base_item=0
            ),
            CtDataField(
                name='Sum of c',
                fld=2,
                base_field=0,
                base_item=0
            ),
        ],
        count=2
    ),
    pivot_table_style_info=CtPivotTableStyle(
        name='PivotTable Style 1',
        show_row_headers=True,
        show_col_headers=True,
        show_row_stripes=False,
        show_col_stripes=False,
        show_last_column=True
    ),
    name='PivotTable2',
    cache_id=6,
    apply_number_formats=False,
    apply_border_formats=False,
    apply_font_formats=False,
    apply_pattern_formats=False,
    apply_alignment_formats=False,
    apply_width_height_formats=True,
    data_caption='Values',
    updated_version=3,
    min_refreshable_version=3,
    show_calc_mbrs=False,
    use_auto_formatting=True,
    item_print_titles=True,
    created_version=3,
    indent=0,
    outline=True,
    outline_data=True,
    multiple_field_filters=False
)

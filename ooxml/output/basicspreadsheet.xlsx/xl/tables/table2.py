from ooxml.models.ct_auto_filter import CtAutoFilter
from ooxml.models.ct_table_column import CtTableColumn
from ooxml.models.ct_table_columns import CtTableColumns
from ooxml.models.ct_table_style_info import CtTableStyleInfo
from ooxml.models.table import Table


obj = Table(
    auto_filter=CtAutoFilter(
        ref='D30:F35'
    ),
    table_columns=CtTableColumns(
        table_column=[
            CtTableColumn(
                id=1,
                name='Column1'
            ),
            CtTableColumn(
                id=2,
                name='Column2'
            ),
            CtTableColumn(
                id=3,
                name='Column3'
            ),
        ],
        count=3
    ),
    table_style_info=CtTableStyleInfo(
        name='Table Style 1',
        show_first_column=False,
        show_last_column=False,
        show_row_stripes=True,
        show_column_stripes=False
    ),
    id=3,
    name='Table3',
    display_name='Table3',
    ref='D30:F35',
    totals_row_shown=False
)

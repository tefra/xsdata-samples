from ooxml.models.ct_array import Variant
from ooxml.models.ct_array import Vector
from ooxml.models.ct_vector_lpstr import CtVectorLpstr
from ooxml.models.ct_vector_variant import CtVectorVariant
from ooxml.models.i4 import I4
from ooxml.models.lpstr import Lpstr
from ooxml.models.properties_2 import Properties2
from ooxml.models.st_vector_base_type import StVectorBaseType


obj = Properties2(
    template='TM16400880',
    manager='',
    company='',
    scale_crop=False,
    heading_pairs=CtVectorVariant(
        vector=Vector(
            choice=[
                Variant(
                    choice=Lpstr(
                        value='Worksheets'
                    )
                ),
                Variant(
                    choice=I4(
                        value=6
                    )
                ),
                Variant(
                    choice=Lpstr(
                        value='Named Ranges'
                    )
                ),
                Variant(
                    choice=I4(
                        value=6
                    )
                ),
            ],
            base_type=StVectorBaseType.VARIANT,
            size=4
        )
    ),
    titles_of_parts=CtVectorLpstr(
        vector=Vector(
            choice=[
                Lpstr(
                    value='Start'
                ),
                Lpstr(
                    value='Overview'
                ),
                Lpstr(
                    value='Start-Up Costs Template'
                ),
                Lpstr(
                    value='Start-Up Costs Example'
                ),
                Lpstr(
                    value='P&L Template'
                ),
                Lpstr(
                    value='P&L Example'
                ),
                Lpstr(
                    value='Overview!Print_Area'
                ),
                Lpstr(
                    value="'P&L Example'!Print_Area"
                ),
                Lpstr(
                    value="'P&L Template'!Print_Area"
                ),
                Lpstr(
                    value='Start!Print_Area'
                ),
                Lpstr(
                    value="'Start-Up Costs Example'!Print_Area"
                ),
                Lpstr(
                    value="'Start-Up Costs Template'!Print_Area"
                ),
            ],
            base_type=StVectorBaseType.LPSTR,
            size=12
        )
    ),
    links_up_to_date=False,
    shared_doc=False,
    hyperlink_base='',
    hyperlinks_changed=False,
    application='Microsoft Excel',
    app_version='16.0300',
    doc_security=0
)

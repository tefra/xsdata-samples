from ooxml.models.ct_common_slide_view_properties import CtCommonSlideViewProperties
from ooxml.models.ct_common_view_properties import CtCommonViewProperties
from ooxml.models.ct_guide import CtGuide
from ooxml.models.ct_guide_list import CtGuideList
from ooxml.models.ct_normal_view_portion import CtNormalViewPortion
from ooxml.models.ct_normal_view_properties import CtNormalViewProperties
from ooxml.models.ct_notes_text_view_properties import CtNotesTextViewProperties
from ooxml.models.ct_outline_view_properties import CtOutlineViewProperties
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_ratio import CtRatio
from ooxml.models.ct_scale2_d import CtScale2D
from ooxml.models.ct_slide_sorter_view_properties import CtSlideSorterViewProperties
from ooxml.models.ct_slide_view_properties import CtSlideViewProperties
from ooxml.models.st_direction_3 import StDirection3
from ooxml.models.view_pr import ViewPr


obj = ViewPr(
    normal_view_pr=CtNormalViewProperties(
        restored_left=CtNormalViewPortion(
            sz=13668,
            auto_adjust=False
        ),
        restored_top=CtNormalViewPortion(
            sz=90929
        ),
        show_outline_icons=False
    ),
    slide_view_pr=CtSlideViewProperties(
        c_sld_view_pr=CtCommonSlideViewProperties(
            c_view_pr=CtCommonViewProperties(
                scale=CtScale2D(
                    sx=CtRatio(
                        n=80,
                        d=100
                    ),
                    sy=CtRatio(
                        n=80,
                        d=100
                    )
                ),
                origin=CtPoint2D(
                    x=-90,
                    y=-168
                ),
                var_scale=True
            ),
            guide_lst=CtGuideList(
                guide=[
                    CtGuide(
                        orient=StDirection3.HORZ,
                        pos=2160
                    ),
                    CtGuide(
                        pos=2880
                    ),
                ]
            )
        )
    ),
    outline_view_pr=CtOutlineViewProperties(
        c_view_pr=CtCommonViewProperties(
            scale=CtScale2D(
                sx=CtRatio(
                    n=33,
                    d=100
                ),
                sy=CtRatio(
                    n=33,
                    d=100
                )
            ),
            origin=CtPoint2D(
                x=0,
                y=0
            )
        )
    ),
    notes_text_view_pr=CtNotesTextViewProperties(
        c_view_pr=CtCommonViewProperties(
            scale=CtScale2D(
                sx=CtRatio(
                    n=100,
                    d=100
                ),
                sy=CtRatio(
                    n=100,
                    d=100
                )
            ),
            origin=CtPoint2D(
                x=0,
                y=0
            )
        )
    ),
    sorter_view_pr=CtSlideSorterViewProperties(
        c_view_pr=CtCommonViewProperties(
            scale=CtScale2D(
                sx=CtRatio(
                    n=66,
                    d=100
                ),
                sy=CtRatio(
                    n=66,
                    d=100
                )
            ),
            origin=CtPoint2D(
                x=0,
                y=0
            )
        )
    ),
    grid_spacing=CtPositiveSize2D(
        cx=78028800,
        cy=78028800
    )
)

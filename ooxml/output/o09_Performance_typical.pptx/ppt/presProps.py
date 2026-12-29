from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.ct_empty_2 import CtEmpty2
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_show_properties import CtShowProperties
from ooxml.models.presentation_pr import PresentationPr
from ooxml.models.st_scheme_color_val import StSchemeColorVal


obj = PresentationPr(
    show_pr=CtShowProperties(
        present_or_browse_or_kiosk=CtEmpty2(

        ),
        sld_all_or_sld_rg_or_cust_show=CtEmpty2(

        ),
        pen_clr=CtColor1(
            choice=CtSchemeColor(
                val=StSchemeColorVal.TX1
            )
        ),
        show_narration=True
    )
)

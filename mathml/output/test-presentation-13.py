from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Msline
from mathml.models.org.w3.pkg_1998.math.math_ml import MslineAttributesMslinethickness
from mathml.models.org.w3.pkg_1998.math.math_ml import Mstack


obj = Math(
    choice=[
        Mstack(
            choice=[
                Msline(
                    mslinethickness=MslineAttributesMslinethickness.THIN
                ),
            ]
        ),
    ]
)

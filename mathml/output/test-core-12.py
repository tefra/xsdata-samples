from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mo
from mathml.models.org.w3.pkg_1998.math.math_ml import MoAttributesFence
from mathml.models.org.w3.pkg_1998.math.math_ml import MoAttributesSeparator
from mathml.models.org.w3.pkg_1998.math.math_ml import Mrow


obj = Math(
    choice=[
        Mrow(
            choice=[
                Mo(
                    fence=MoAttributesFence.TRUE,
                    content=[
                        '(',
                    ]
                ),
                Mo(
                    separator=MoAttributesSeparator.TRUE,
                    content=[
                        ',',
                    ]
                ),
            ]
        ),
    ]
)

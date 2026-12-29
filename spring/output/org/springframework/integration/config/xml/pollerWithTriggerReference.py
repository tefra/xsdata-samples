from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Poller


obj = Beans(
    choice=[
        Poller(
            trigger='trigger',
            receive_timeout='1234',
            id='poller',
            default=True
        ),
        Bean(
            id='trigger',
            class_value='org.springframework.integration.config.TestTrigger'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)

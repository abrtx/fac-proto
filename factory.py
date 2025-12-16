from typing import Protocol, Type
from Models.dbsettings import DBSettings

class DBConnect(Protocol):
    def connect(self, config: DBSettings) -> None:
        ...

class MySQLConnect:
    def connect(self, config: DBSettings) -> None:
        print("Connecting to MySQL...")
        print(
            f"mysql://{config.user}:***@"
            f"{config.server}:{config.port}/{config.database}"
        )


class ConnectFactory:
    def __init__(self, connector_cls: Type[DBConnect]) -> None:
        self._connector_cls = connector_cls

    def create(self) -> DBConnect:
        return self._connector_cls()

    
# Usage
# factory = ConnectFactory(MySQLConnect)
# connector = factory.create()
# connector.connect("mysql://localhost:3306/db")

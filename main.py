from factory import ConnectFactory, MySQLConnect
from Models.dbsettings import DBSettings

def main() -> None:
    settings = DBSettings()  # loads from .env automatically

    factory = ConnectFactory(MySQLConnect)
    connector = factory.create()
    connector.connect(settings)


if __name__ == "__main__":
    main()



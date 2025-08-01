from base64 import b64encode


class CouchDBConnector:

    HOST = "localhost"
    PORT = 5984
    DB_NAME = "couchdb_python"
    USER = "admin"
    PASSWORD = "admin123"

    @classmethod
    def get_database_url(cls) -> str:
        return "http://{}:{}@{}:{}/{}".format(
            cls.USER, cls.PASSWORD, cls.HOST, cls.PORT, cls.DB_NAME)

    @classmethod
    def get_auth_header(cls) -> dict:
        credentials = f"{cls.USER}:{cls.PASSWORD}".encode()

        return {
            "Authorization": "Basic " + b64encode(credentials).decode(),
            "Content-Type": "application/json"
        }

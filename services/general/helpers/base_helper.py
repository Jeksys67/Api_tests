from utils.api_utils import ApiUtils


class BaseHelper:
    def __init__(self, api_utils: ApiUtils):
        self.api_utils = api_utils

    @staticmethod
    def build_endpoint(endpoint: str, entity_id: int) -> str:
        return f"{endpoint}{entity_id}/"

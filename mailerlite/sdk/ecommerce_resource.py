from __future__ import absolute_import

from mailerlite.sdk._params import query_params


class EcommerceResource(object):
    # E-commerce base API uri
    base_api_url = "api/ecommerce/shops"

    def __init__(self, api_client):
        self.api_client = api_client

    def _shop_url(self, shop_id, path=""):
        self._check_id("shop_id", shop_id)

        return f"{self.base_api_url}/{shop_id}{path}"

    @staticmethod
    def _check_id(name, value):
        if not isinstance(value, int):
            raise TypeError(
                f"`{name}` type is not valid. Expected `int`, got {type(value)}."
            )

    @staticmethod
    def _query_params(kwargs, available_params):
        return query_params(kwargs, available_params)

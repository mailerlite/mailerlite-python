from __future__ import absolute_import


class Campaigns(object):
    # Campaigns base API uri
    base_api_url = "api/campaigns"

    def __init__(self, api_client):
        self.api_client = api_client

    def create(self, campaign):
        """
        Create a campaign
        Ref: https://developers.mailerlite.com/docs/campaigns.html#create-a-campaign

        To build the emails with the simple editor, set `editor` to `EDITOR_SIMPLE`
        in each email, and do not send `content`. Then edit the emails with
        `client.emails`. `template_id` is optional: the simple editor template
        that the email starts from. It is a template from the shared gallery, or
        a template that you saved from your own email with
        `client.emails.create_template()`. It needs `editor`. All emails of the
        campaign must have the same `editor` and `template_id`.

        :param campaign: dict A dict that contains all campaign related arguments
        :return: JSON array
        :rtype: dict
        """

        return self.api_client.request("POST", self.base_api_url, body=campaign).json()

    def update(self, campaign_id, campaign):
        """
        Update campaign

        Provides ability to update single campaign.
        Ref: https://developers.mailerlite.com/docs/campaigns.html#update-campaign

        Only `create()` accepts `editor` and `template_id` in the emails.

        :param campaign_id: int Id of the campaign
        :param campaign: dict A dict that contains all campaign related arguments
        :return: JSON array
        :rtype: dict
        """

        if not isinstance(campaign_id, int):
            raise TypeError(
                f"`campaign_id` type is not valid. Expected `int`, got {type(campaign_id)}."
            )

        return self.api_client.request(
            "PUT", f"{self.base_api_url}/{campaign_id}", body=campaign
        ).json()

    def get(self, campaign_id):
        """
        Get a campaign

        Returns information about single campaign.
        Ref: https://developers.mailerlite.com/docs/campaigns.html#get-a-campaign

        :param campaign_id: int Id of the campaign
        :return: JSON array
        :rtype: dict
        """

        if not isinstance(campaign_id, int):
            raise TypeError(
                f"`campaign_id` type is not valid. Expected `int`, got {type(campaign_id)}."
            )

        return self.api_client.request(
            "GET", f"{self.base_api_url}/{campaign_id}"
        ).json()

    def list(self, **kwargs):
        """
        Campaign list

        Returns a list of all campaigns.
        Ref: https://developers.mailerlite.com/docs/campaigns.html#campaign-list

        :param **kwargs: dict Allows you to pass additional arguments as query params (filter, limit and page)
        :return: JSON array
        :rtype: dict
        """

        available_params = ["filter", "page", "limit"]

        params = locals()
        query_params = {}
        for key, val in params["kwargs"].items():
            if key not in available_params:
                raise TypeError("Got an unknown argument '%s'" % key)

            if key == "filter":
                for filter_key, filter_value in val.items():
                    query_params[f"filter[{filter_key}]"] = filter_value
            else:
                query_params[key] = val

        return self.api_client.request("GET", self.base_api_url, query_params).json()

    def schedule(self, campaign_id, schedule):
        """
        Schedule a campaign

        Provides with ability to schedule existing campaign.
        Ref: https://developers.mailerlite.com/docs/campaigns.html#schedule-a-campaign

        :param campaign_id: int Id of the campaign
        :param schedule: dict A dict with relevant parametes for scheduling campaign
        :return: JSON array
        :rtype: dict
        """

        if not isinstance(campaign_id, int):
            raise TypeError(
                f"`campaign_id` type is not valid. Expected `int`, got {type(campaign_id)}."
            )

        return self.api_client.request(
            "POST",
            f"{self.base_api_url}/{campaign_id}/schedule",
            body=schedule,
        ).json()

    def cancel(self, campaign_id):
        """
        Cancel a ready campaign

        Provides with ability to cancel a campaign that is currently in a ready state.
        Ref: https://developers.mailerlite.com/docs/campaigns.html#cancel-a-ready-campaign

        :param campaign_id: int Id of the campaign
        :return: JSON array
        :rtype: dict
        """

        if not isinstance(campaign_id, int):
            raise TypeError(
                f"`campaign_id` type is not valid. Expected `int`, got {type(campaign_id)}."
            )

        return self.api_client.request(
            "POST", f"{self.base_api_url}/{campaign_id}/cancel"
        ).json()

    def start_deliverability_check(self, campaign_id):
        """
        Start a deliverability check

        Checks a draft campaign's content and inbox placement before it is sent.
        Content checks finish in seconds, inbox placement takes a few minutes, so
        poll `get_deliverability_check()` until `placement.status` is `complete` or `failed`.
        Returns the running check instead of starting another. Limited to 10
        starts per hour per account.
        Ref: https://developers.mailerlite.com/api/campaigns#start-a-deliverability-check

        :param campaign_id: int Id of the campaign
        :return: JSON array
        :rtype: dict
        """

        if not isinstance(campaign_id, int):
            raise TypeError(
                f"`campaign_id` type is not valid. Expected `int`, got {type(campaign_id)}."
            )

        return self.api_client.request(
            "POST", f"{self.base_api_url}/{campaign_id}/deliverability-checks"
        ).json()

    def get_deliverability_check(self, campaign_id, check_id):
        """
        Get a deliverability check

        `score` is null until the check is complete. `is_outdated` turns true once
        the email changes, so start a new check after editing it.
        Ref: https://developers.mailerlite.com/api/campaigns#get-a-deliverability-check

        :param campaign_id: int Id of the campaign
        :param check_id: int Id of the deliverability check
        :return: JSON array
        :rtype: dict
        """

        if not isinstance(campaign_id, int):
            raise TypeError(
                f"`campaign_id` type is not valid. Expected `int`, got {type(campaign_id)}."
            )

        if not isinstance(check_id, int):
            raise TypeError(
                f"`check_id` type is not valid. Expected `int`, got {type(check_id)}."
            )

        return self.api_client.request(
            "GET", f"{self.base_api_url}/{campaign_id}/deliverability-checks/{check_id}"
        ).json()

    def delete(self, campaign_id):
        """
        Delete a campaign

        Provides with ability to delete existing campaign.
        Ref: https://developers.mailerlite.com/docs/campaigns.html#delete-a-campaign

        :param campaign_id: int Id of the campaign
        :raises: :class: `TypeError` : `campaign_id` type is not valid
        :raises: :class: `requests.HTTPError` : API request failed, e.g. campaign was not found
        :return: `true` if action was successful
        :rtype: bool
        """

        if not isinstance(campaign_id, int):
            raise TypeError(
                f"`campaign_id` type is not valid. Expected `int`, got {type(campaign_id)}."
            )

        self.api_client.request("DELETE", f"{self.base_api_url}/{campaign_id}")

        return True

    def activity(self, campaign_id):
        """
        Get subscribers' activity of a sent campaign

        Returns subscribers' activity of a campaign.
        Ref: https://developers.mailerlite.com/docs/campaigns.html#get-subscribers-activity-of-a-sent-campaign

        :param campaign_id: int Id of the campaign
        :return: JSON array
        :rtype: dict
        """

        if not isinstance(campaign_id, int):
            raise TypeError(
                f"`campaign_id` type is not valid. Expected `int`, got {type(campaign_id)}."
            )

        return self.api_client.request(
            "POST", f"{self.base_api_url}/{campaign_id}/reports/subscriber-activity"
        ).json()

    def languages(self):
        """
        Campaign languages

        Returns a list of all campaign languages available.
        Ref: https://developers.mailerlite.com/docs/campaign-languages.html#response

        :return: JSON array
        :rtype: dict
        """

        return self.api_client.request("GET", f"{self.base_api_url}/languages").json()

    def ecommerce_stats(self, campaign_id, shop_id):
        """
        Get the orders and revenue a campaign earned in one shop
        Ref: https://developers.mailerlite.com/docs/ecommerce/shops

        :param campaign_id: int Campaign ID
        :param shop_id: int Shop ID
        :return: JSON array
        :rtype: dict
        """

        if not isinstance(campaign_id, int):
            raise TypeError(
                f"`campaign_id` type is not valid. Expected `int`, got {type(campaign_id)}."
            )

        return self.api_client.request(
            "GET",
            f"{self.base_api_url}/{campaign_id}/reports/ecommerce",
            {"shop_id": shop_id},
        ).json()

    def ecommerce_orders(self, campaign_id, shop_id, **kwargs):
        """
        List the orders a campaign has in one shop
        Ref: https://developers.mailerlite.com/docs/ecommerce/shops

        :param campaign_id: int Campaign ID
        :param shop_id: int Shop ID
        :param **kwargs: You can pass additional arguments - page or limit
        :return: JSON array
        :rtype: dict
        """

        if not isinstance(campaign_id, int):
            raise TypeError(
                f"`campaign_id` type is not valid. Expected `int`, got {type(campaign_id)}."
            )

        query_params = {"shop_id": shop_id}
        for key, val in kwargs.items():
            if key not in ["page", "limit"]:
                raise TypeError("Got an unknown argument '%s'" % key)
            query_params[key] = val

        return self.api_client.request(
            "GET",
            f"{self.base_api_url}/{campaign_id}/reports/ecommerce/orders",
            query_params,
        ).json()

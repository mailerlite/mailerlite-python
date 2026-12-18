import os
from datetime import datetime, timedelta

import mailerlite as MailerLite
import pytest
import requests
import vcr
from dotenv import load_dotenv
from mailerlite.sdk.emails import EDITOR_SIMPLE
from pytest import fixture

from tests.conftest import load_fixture


@fixture
def campaign_keys():
    return [
        "id",
        "account_id",
        "name",
        "type",
        "status",
        "settings",
        "filter",
        "filter_for_humans",
        "delivery_schedule",
        "language_id",
        "updated_at",
        "scheduled_for",
        "queued_at",
        "started_at",
        "finished_at",
        "stopped_at",
        "default_email_id",
        "emails",
        "used_in_automations",
        "type_for_humans",
        "is_stopped",
        "has_winner",
        "winner_version_for_human",
        "winner_sending_time_for_humans",
        "winner_selected_manually_at",
        "uses_ecommerce",
        "uses_survey",
        "can_be_scheduled",
        "warnings",
        "is_currently_sending_out",
    ]


@fixture
def campaign_activity_keys():
    return ["id", "opens_count", "clicks_count"]


@fixture
def campaign_language_keys():
    return ["id", "shortcode", "iso639", "name", "direction"]


class TestCampaigns:
    @classmethod
    def setup_class(self):
        load_dotenv()

        self.client = MailerLite.Client({"api_key": os.getenv("API_KEY")})

    def test_api_url_is_properly_set(self):
        assert self.client.campaigns.base_api_url == "api/campaigns"

    @vcr.use_cassette(
        "tests/vcr_cassettes/campaign-create.yml", filter_headers=["Authorization"]
    )
    def test_given_proper_parameters_when_user_calls_create_then_new_campaign_is_created(
        self, campaign_keys
    ):
        params = {
            "name": "Test Campaign",
            "language_id": 1,
            "type": "regular",
            "emails": [
                {
                    "subject": "This is a test campaign",
                    "from_name": "Test Man",
                    "from": "sdk@igor.fail",
                    "content": "<html><body><h1>Test</h1></body></html>",
                }
            ],
        }

        response = self.client.campaigns.create(params)
        pytest.entity_id = response["data"]["id"]

        assert isinstance(response, dict)
        assert isinstance(response["data"], dict)
        assert set(campaign_keys).issubset(response["data"].keys())
        assert response["data"]["name"] == params["name"]
        assert int(response["data"]["language"]["id"]) == params["language_id"]
        assert response["data"]["type"] == params["type"]

    def test_given_incorrect_campaign_id_when_calling_update_then_type_error_is_returned(
        self,
    ):
        with pytest.raises(TypeError):
            self.client.campaigns.update("1234", {})

    @vcr.use_cassette(
        "tests/vcr_cassettes/campaign-update.yml", filter_headers=["Authorization"]
    )
    def test_given_correct_parameters_when_user_calls_update_then_existing_campaign_is_updated(
        self, campaign_keys
    ):
        params = {
            "name": "New Campaign Name",
            "language_id": 1,
            "emails": [
                {
                    "subject": "This is a new test campaign subject",
                    "from_name": "Test Man",
                    "from": "sdk@igor.fail",
                }
            ],
        }

        response = self.client.campaigns.update(int(pytest.entity_id), params)

        assert isinstance(response, dict)
        assert isinstance(response["data"], dict)
        assert set(campaign_keys).issubset(response["data"].keys())
        assert response["data"]["name"] == params["name"]
        assert int(response["data"]["language_id"]) == params["language_id"]

    def test_given_incorrect_campaign_id_when_calling_get_then_type_error_is_returned(
        self,
    ):
        with pytest.raises(TypeError):
            self.client.campaigns.get("1234")

    @vcr.use_cassette(
        "tests/vcr_cassettes/campaign-get.yml", filter_headers=["Authorization"]
    )
    def test_given_correct_campaign_id_when_calling_get_then_campaign_is_returned(
        self, campaign_keys
    ):
        response = self.client.campaigns.get(int(pytest.entity_id))

        assert isinstance(response, dict)
        assert isinstance(response["data"], dict)
        assert set(campaign_keys).issubset(response["data"].keys())

    @vcr.use_cassette(
        "tests/vcr_cassettes/campaign-list.yml", filter_headers=["Authorization"]
    )
    def test_list_of_all_campaigns_should_be_returned(self, campaign_keys):
        response = self.client.campaigns.list(
            limit=10, page=1, filter={"status": "draft"}
        )

        assert isinstance(response, dict)
        assert isinstance(response["data"], list)
        assert isinstance(response["data"][0], dict)
        assert set(campaign_keys).issubset(response["data"][0].keys())

    def test_given_incorrect_campaign_id_when_calling_schedule_then_type_error_is_returned(
        self,
    ):
        with pytest.raises(TypeError):
            self.client.campaigns.schedule("1234", {})

    @vcr.use_cassette(
        "tests/vcr_cassettes/campaign-schedule.yml", filter_headers=["Authorization"]
    )
    def test_given_correct_campaign_id_and_schedule_parameters_when_calling_schedule_then_campaign_schedule_is_updated(
        self,
    ):
        # Use fixed date that matches the VCR cassette recording
        date = "2025-09-21"

        params = {
            "delivery": "scheduled",
            "schedule": {"date": date, "hours": "22", "minutes": "00"},
        }

        response = self.client.campaigns.schedule(int(pytest.entity_id), params)

        assert isinstance(response, dict)
        assert isinstance(response["data"], dict)
        schedule_date = datetime.strptime(
            response["data"]["scheduled_for"], "%Y-%m-%d %H:%M:%S"
        )
        assert schedule_date.date().strftime("%Y-%m-%d") == date

    def test_given_incorrect_campaign_id_when_calling_cancel_then_type_error_is_returned(
        self,
    ):
        with pytest.raises(TypeError):
            self.client.campaigns.cancel("1234")

    @vcr.use_cassette(
        "tests/vcr_cassettes/campaign-cancel.yml", filter_headers=["Authorization"]
    )
    def test_given_correct_campaign_id_when_calling_cancel_then_campaign_is_going_to_be_cancelled(
        self,
    ):
        response = self.client.campaigns.cancel(int(pytest.entity_id))

        assert response["data"]["status"] == "draft"

    def test_given_incorrect_campaign_id_when_calling_delete_then_type_error_is_returned(
        self,
    ):
        with pytest.raises(TypeError):
            self.client.campaigns.delete("1234")

    @vcr.use_cassette(
        "tests/vcr_cassettes/campaign-delete.yml", filter_headers=["Authorization"]
    )
    def test_given_correct_campaign_id_when_calling_delete_then_campaign_is_removed(
        self,
    ):
        response = self.client.campaigns.delete(int(pytest.entity_id))

        assert response is True

        with pytest.raises(requests.HTTPError):
            self.client.campaigns.delete(121212)

    def test_given_incorrect_campaign_id_when_calling_activity_then_type_error_is_returned(
        self,
    ):
        with pytest.raises(TypeError):
            self.client.campaigns.activity("1234")

    @vcr.use_cassette(
        "tests/vcr_cassettes/campaign-activity.yml", filter_headers=["Authorization"]
    )
    def test_given_correct_campaign_id_when_calling_activity_then_campaign_activity_information_is_returned(
        self, campaign_activity_keys
    ):
        response = self.client.campaigns.activity(139788917762163910)

        print(response["data"][0].keys())
        assert isinstance(response, dict)
        assert isinstance(response["data"], list)
        assert set(campaign_activity_keys).issubset(response["data"][0].keys())

    @vcr.use_cassette(
        "tests/vcr_cassettes/campaign-languages.yml", filter_headers=["Authorization"]
    )
    def test_list_of_all_supported_languages_in_campaign(self, campaign_language_keys):
        response = self.client.campaigns.languages()

        assert isinstance(response, dict)
        assert isinstance(response["data"], list)
        assert set(campaign_language_keys).issubset(response["data"][0].keys())


class TestCreateSimpleEditorCampaign:
    def test_create_sends_the_editor_and_no_content(self, mock_api):
        mock_api.add_response(201, load_fixture("campaign_simple_editor.json"))
        client = MailerLite.Client({"api_key": "1234567890"})
        params = {
            "name": "Simple editor campaign",
            "type": "regular",
            "emails": [
                {
                    "subject": "Hello",
                    "from_name": "Sender",
                    "from": "sender@example.com",
                    "reply_to": "reply@example.com",
                    "editor": EDITOR_SIMPLE,
                    "template_id": 789,
                }
            ],
        }

        response = client.campaigns.create(params)

        assert mock_api.last_request.method == "POST"
        assert (
            mock_api.last_request.url == "https://connect.mailerlite.com/api/campaigns"
        )
        assert mock_api.last_body == {
            "name": "Simple editor campaign",
            "type": "regular",
            "emails": [
                {
                    "subject": "Hello",
                    "from_name": "Sender",
                    "from": "sender@example.com",
                    "reply_to": "reply@example.com",
                    "editor": "simple",
                    "template_id": 789,
                }
            ],
        }
        assert "content" not in mock_api.last_body["emails"][0]
        assert response["data"]["emails"][0]["id"] == "123"
        assert response["data"]["emails"][0]["type"] == "builder_inline_email"

    def test_editor_simple_is_exported_from_the_package(self):
        assert EDITOR_SIMPLE == "simple"
        assert MailerLite.EDITOR_SIMPLE == EDITOR_SIMPLE


@pytest.mark.parametrize(
    "filters, expected_params",
    [
        ({}, {"limit": 10}),
        ({"filter": None}, {"limit": 10}),
        ({"filter": {"status": "ready"}}, {"limit": 10, "filter[status]": "ready"}),
    ],
)
def test_list_sends_optional_filter(filters, expected_params, sent_request):
    client = MailerLite.Client({"api_key": "test"})

    client.campaigns.list(limit=10, **filters)

    request = sent_request()
    assert request.method == "GET"
    assert request.path == "/campaigns"
    assert request.params == expected_params


class TestDeliverabilityCheck:
    def setup_method(self):
        self.client = MailerLite.Client({"api_key": "1234567890"})

    def test_start_posts_to_the_campaign_checks(self, mock_api):
        mock_api.add_response(202, load_fixture("deliverability_check_started.json"))

        response = self.client.campaigns.start_deliverability_check(42)

        assert mock_api.last_request.method == "POST"
        assert (
            mock_api.last_request.url
            == "https://connect.mailerlite.com/api/campaigns/42/deliverability-checks"
        )
        assert response["data"]["status"] == "pending"
        assert response["data"]["score"] is None

    def test_get_reads_the_check(self, mock_api):
        mock_api.add_response(200, load_fixture("deliverability_check.json"))

        response = self.client.campaigns.get_deliverability_check(42, 1)

        assert mock_api.last_request.method == "GET"
        assert (
            mock_api.last_request.url
            == "https://connect.mailerlite.com/api/campaigns/42/deliverability-checks/1"
        )
        assert response["data"]["score"] == 82
        assert response["data"]["checks"][0]["findings"][0]["phrase"] == "act now"

    @pytest.mark.parametrize(
        "call",
        [
            lambda campaigns: campaigns.start_deliverability_check("42"),
            lambda campaigns: campaigns.get_deliverability_check("42", 1),
            lambda campaigns: campaigns.get_deliverability_check(42, "1"),
        ],
    )
    def test_rejects_ids_that_are_not_ints(self, call):
        with pytest.raises(TypeError):
            call(self.client.campaigns)

"""Tests for the v3.5.1 ``about`` endpoint (GET /api/v3/about) against a fake transport."""

from datetime import UTC, datetime
from uuid import UUID

import httpx2
import pytest

from veeam_spc.v3_5_1 import AuthenticatedClient
from veeam_spc.v3_5_1.api.about import get_about_information as about_api

BASE_URL = "https://vspc/api/v3"
TOKEN = "token"
ABOUT_PATH = "/api/v3/about"

PAYLOAD = {
    "data": {
        "installationId": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
        "installationDate": "2026-01-02T03:04:05+00:00",
        "serverVersion": "9.1.0.1234",
        "actualVawVersion": "6.3.0.1",
    }
}


class RecordingHandler:
    """httpx2 transport handler that answers with a fixed payload and records requests."""

    def __init__(self, payload=None, status_code=200):
        self.payload = PAYLOAD if payload is None else payload
        self.status_code = status_code
        self.requests = []

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        self.requests.append(request)
        return httpx2.Response(self.status_code, json=self.payload)

    @property
    def last_request(self) -> httpx2.Request:
        assert self.requests, "no request was sent to the fake server"
        return self.requests[-1]


@pytest.fixture
def handler():
    return RecordingHandler()


@pytest.fixture
def transport(handler):
    return httpx2.MockTransport(handler)


@pytest.fixture
def client(transport):
    return AuthenticatedClient(
        base_url=BASE_URL,
        token=TOKEN,
        httpx_args={"transport": transport},
    )


def test_sync_parses_about_fields(client, handler):
    response = about_api.sync(client=client)

    assert handler.requests, "the endpoint was not called"
    assert response.data is not None
    assert response.data.server_version == "9.1.0.1234"
    assert response.data.actual_vaw_version == "6.3.0.1"
    assert response.data.installation_id == UUID("3fa85f64-5717-4562-b3fc-2c963f66afa6")
    assert response.data.installation_date == datetime(
        2026, 1, 2, 3, 4, 5, tzinfo=UTC
    )


def test_sync_sends_expected_request(client, handler):
    about_api.sync(client=client)

    request = handler.last_request
    assert request.method == "GET"
    assert request.url.path == ABOUT_PATH
    assert request.headers["Authorization"] == f"Bearer {TOKEN}"


def test_sync_detailed_returns_status_and_parsed_body(client, handler):
    response = about_api.sync_detailed(client=client)

    assert handler.requests, "the endpoint was not called"
    assert response.status_code == 200
    assert response.parsed is not None
    assert response.parsed.data.server_version == "9.1.0.1234"


@pytest.mark.asyncio
async def test_asyncio_parses_about_fields(client, handler):
    response = await about_api.asyncio(client=client)

    assert handler.requests, "the endpoint was not called"
    assert response.data.server_version == "9.1.0.1234"
    assert response.data.installation_id == UUID("3fa85f64-5717-4562-b3fc-2c963f66afa6")
    assert response.data.installation_date == datetime(
        2026, 1, 2, 3, 4, 5, tzinfo=UTC
    )

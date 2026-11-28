# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

from unittest import mock

import pytest

from django_baselinker import settings as baselinker_settings
from django_baselinker.utils.client import BaselinkerClient

API_URL = "https://api.baselinker.example/connector.php"


@pytest.fixture
def post():
    with mock.patch("django_baselinker.utils.client.requests.post") as patched:
        patched.return_value.status_code = 200
        patched.return_value.json.return_value = {"status": "SUCCESS"}
        yield patched


def test_default_timeout_is_30_seconds():
    assert baselinker_settings.BASELINKER_TIMEOUT_S == 30


def test_request_passes_the_timeout_setting(post, monkeypatch):
    monkeypatch.setattr(baselinker_settings, "BASELINKER_TIMEOUT_S", 7)

    BaselinkerClient(API_URL, "token").make_request("getSeries", {})

    assert post.call_args.kwargs["timeout"] == 7

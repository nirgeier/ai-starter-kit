from __future__ import annotations

import os

os.environ.setdefault("AI_PROVIDER", "mock")
os.environ.setdefault("AI_MODEL", "mock-extractor-v1")

import pytest
from fastapi.testclient import TestClient

from support_assistant.main import create_app


@pytest.fixture()
def app():
    return create_app()


@pytest.fixture()
def client(app):
    with TestClient(app) as test_client:
        yield test_client

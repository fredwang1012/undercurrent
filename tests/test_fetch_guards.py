"""Fetch scripts must fail loudly instead of writing a bad or partial snapshot."""

import pytest
import requests

from undercurrent.data.soyoil_iowa import fetch_soyoil_iowa

LISTING = (
    "<table><tbody><tr><td><time datetime='2020-01-07T00:00:00Z'></time>"
    "<a href='/f/20200107_NW_GR116.TXT'>x</a></td></tr></tbody></table>"
)


class Response:
    def __init__(self, text="", status=200):
        self.text, self.status_code = text, status

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"HTTP {self.status_code}")


def _stub_get(monkeypatch, listing=LISTING, listing_status=200, txt_status=200):
    """Page 0 of the listing has one entry, later pages are empty; TXT downloads return "txt"."""

    def get(url, **kwargs):
        if "params" in kwargs:
            page = kwargs["params"]["page"]
            return Response(listing if page == 0 else "", listing_status)
        return Response("txt", txt_status)

    monkeypatch.setattr(fetch_soyoil_iowa.common, "get_with_retry", get)


def test_esmis_fetch_succeeds_on_a_good_listing(monkeypatch):
    _stub_get(monkeypatch)
    assert [r["text"] for r in fetch_soyoil_iowa.fetch_esmis()] == ["txt"]


def test_esmis_listing_403_fails(monkeypatch):
    _stub_get(monkeypatch, listing_status=403)
    with pytest.raises(requests.HTTPError):
        fetch_soyoil_iowa.fetch_esmis()


def test_esmis_txt_404_fails(monkeypatch):
    _stub_get(monkeypatch, txt_status=404)
    with pytest.raises(requests.HTTPError):
        fetch_soyoil_iowa.fetch_esmis()


def test_esmis_zero_listing_entries_fails(monkeypatch):
    _stub_get(monkeypatch, listing="<html></html>")
    with pytest.raises(RuntimeError, match="no NW_GR116 releases"):
        fetch_soyoil_iowa.fetch_esmis()

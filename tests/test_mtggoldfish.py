#!/usr/bin/env python

import pytest
import mtg_parser_custom
from .utils import assert_deck_is_valid


DECK_URL = "https://www.mtggoldfish.com/deck/3935836"


@pytest.mark.slow
@pytest.mark.integration
@pytest.mark.mtggoldfish
def test_parse_deck_no_mock(http_client_facade):
    parser = mtg_parser_custom.mtggoldfish.MtggoldfishDeckParser()
    result = parser.parse_deck(DECK_URL, http_client_facade)
    assert_deck_is_valid(result)

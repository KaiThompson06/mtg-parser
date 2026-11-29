#!/usr/bin/env python

from collections.abc import Iterable
from operator import methodcaller
from typing import Any, Optional
from mtg_parser_custom.card import Card
from mtg_parser_custom.deck_parser import BaseParser
from mtg_parser_custom.aetherhub import AetherhubDeckParser
from mtg_parser_custom.archidekt import ArchidektDeckParser
from mtg_parser_custom.decklist import DecklistDeckParser
from mtg_parser_custom.deckstats import DeckstatsDeckParser
from mtg_parser_custom.moxfield import MoxfieldDeckParser
from mtg_parser_custom.mtggoldfish import MtggoldfishDeckParser
from mtg_parser_custom.mtgjson import MtgjsonDeckParser
from mtg_parser_custom.scryfall import ScryfallDeckParser
from mtg_parser_custom.tappedout import TappedoutDeckParser
from mtg_parser_custom.tcgplayer import TcgplayerDeckParser


__all__ = ['can_handle', 'parse_deck', 'DeckParser']


def can_handle(src: str) -> bool:
    parser = DeckParser()
    return parser.can_handle(src)


def parse_deck(src: str, http_client: Any = None) -> Optional[Iterable[Card]]:
    parser = DeckParser()
    return parser.parse_deck(src, http_client)


class DeckParser(BaseParser):

    _PARSERS = [
        AetherhubDeckParser(),
        ArchidektDeckParser(),
        DeckstatsDeckParser(),
        MoxfieldDeckParser(),
        MtggoldfishDeckParser(),
        MtgjsonDeckParser(),
        ScryfallDeckParser(),
        TappedoutDeckParser(),
        TcgplayerDeckParser(),
        DecklistDeckParser(),
    ]

    def can_handle(self, src: str) -> bool:
        return any(map(methodcaller('can_handle', src), self._PARSERS))


    def parse_deck(self, src: str, http_client: Any = None) -> Optional[Iterable[Card]]:
        for parser in self._PARSERS:
            if parser.can_handle(src):
                deck = parser.parse_deck(src, http_client)
                if deck:
                    return deck
        return None

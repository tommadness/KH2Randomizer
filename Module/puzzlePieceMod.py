"""
Seed mod data for puzzle piece randomization.

How the pieces work in-game (research/puzzle_pieces): static/puzzle_pieces/puzzle_pieces.lua patches the game so that
collecting a crown gives the item listed for its 15jigsaw.bin entry (through the same call a treasure chest uses, with
the item pickup popup), and Jiminy's Journal counts piece tokens. The patcher is the same for every seed; the seed's
choices are a table appended to 15jigsaw.bin:

    0x640  "PZR1"                 marker; without it the patched game behaves exactly like the original
    0x644  u16 token_item[6]      token item ID for each puzzle, in 15jigsaw.bin puzzle order
    0x650  u16 item[entries]      item ID for each 15jigsaw.bin entry (alternate versions of a room share a piece)

The Wardrobe's piece is given by a cutscene, which can't show an item popup without crashing the game, so its puzzle
tutorial window (message 0x503C in msg/<lang>/tt.bar) names the item instead.
"""
import struct

from List.inventory.pieces import PuzzlePieceToken, all_puzzle_piece_tokens

JIGSAW_TABLE_OFFSET = 0x640
JIGSAW_TABLE_MAGIC = 0x31525A50  # "PZR1"
JIGSAW_TOKEN_TABLE = JIGSAW_TABLE_OFFSET + 4
JIGSAW_ITEM_TABLE = JIGSAW_TABLE_OFFSET + 0x10
WARDROBE_TUTORIAL_MESSAGE_ID = 0x503C


def jigsaw_with_seed_table(vanilla_jigsaw: bytes, entry_items: dict[int, int]) -> bytes:
    """vanilla_jigsaw plus the seed table. entry_items maps every 15jigsaw.bin entry index to an item ID."""
    data = bytearray(vanilla_jigsaw)
    if len(data) < 0x800:
        data += bytes(0x800 - len(data))
    entry_count = struct.unpack_from("<I", data, 4)[0]
    if 8 + entry_count * 10 > JIGSAW_TABLE_OFFSET or JIGSAW_ITEM_TABLE + entry_count * 2 > len(data):
        raise ValueError("15jigsaw.bin doesn't have room for the seed table")
    if any(data[JIGSAW_TABLE_OFFSET:JIGSAW_ITEM_TABLE + entry_count * 2]):
        raise ValueError("15jigsaw.bin already has data where the seed table goes")
    if set(entry_items) != set(range(entry_count)):
        raise ValueError(f"expected an item for each of the {entry_count} 15jigsaw.bin entries")
    struct.pack_into("<I", data, JIGSAW_TABLE_OFFSET, JIGSAW_TABLE_MAGIC)
    for index, token in enumerate(all_puzzle_piece_tokens()):
        struct.pack_into("<H", data, JIGSAW_TOKEN_TABLE + index * 2, token.id)
    for entry, item_id in entry_items.items():
        struct.pack_into("<H", data, JIGSAW_ITEM_TABLE + entry * 2, item_id)
    return bytes(data)


def token_item_entry(token: PuzzlePieceToken) -> dict:
    """03system.bin ITEM entry for a token (shaped like Torn Pages: a Recipe-type key item; picture 230 is the generic "???" flag)."""
    return {
        "item_id": token.id, "item_type": "Recipe", "flag_0": 0, "flag_1": 0, "rank": "C", "stat_entry": 0,
        "name": 0x8000 | token.name_message_id, "description": 0x8000 | (token.name_message_id + 1),
        "shop_buy": 0, "shop_sell": 0, "command": 0, "slot": token.inventory_slot, "picture": 230,
        "icon_1": 0, "icon_2": 2,
    }


def token_messages(token: PuzzlePieceToken) -> list[tuple[int, str]]:
    return [
        (token.name_message_id, token.name),
        (token.name_message_id + 1, f"Unlocks the next piece of the\n{token.puzzle} puzzle in Jiminy's Journal."),
    ]


def wardrobe_tutorial_text(item_name: str) -> str:
    """The Wardrobe's puzzle tutorial, with its first line naming the item given there instead of a puzzle piece."""
    return (
        f"You have obtained {item_name}!\n"
        "Puzzle pieces are scattered all over the world."
        "{:clear}Some can only be accessed after learning\n"
        "a certain ability. You can view collected\n"
        "pieces in Jiminy's Journal."
    )

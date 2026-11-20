from dataclasses import dataclass, field

from List.configDict import itemType
from List.inventory.item import InventoryItem


@dataclass(frozen=True)
class PuzzlePieceToken(InventoryItem):
    """
    One piece of a puzzle in Jiminy's Journal. Pieces are given in order: holding N tokens for a puzzle shows its
    pieces #1 to #N as collected, whichever crowns or locations the tokens came from.

    These item IDs are unused by the base game. With puzzle piece randomization on, the seed mod adds their ITEM table
    entries (inventory_slot) and their name and description (sys.bar text IDs name_message_id and the one after it),
    and patches the Journal to count them (see Module/puzzlePieceMod.py and research/puzzle_pieces).
    """
    id: int
    name: str
    puzzle: str
    piece_count: int
    inventory_slot: int
    name_message_id: int
    type: itemType = field(init=False, default=itemType.PIECE)


AwakeningPiece = PuzzlePieceToken(178, "Awakening Piece", "Awakening", 12, 135, 0x5F00)
HeartPiece = PuzzlePieceToken(179, "Heart Piece", "Heart", 12, 136, 0x5F02)
DualityPiece = PuzzlePieceToken(180, "Duality Piece", "Duality", 12, 137, 0x5F04)
FrontierPiece = PuzzlePieceToken(181, "Frontier Piece", "Frontier", 12, 138, 0x5F06)
DaylightPiece = PuzzlePieceToken(182, "Daylight Piece", "Daylight", 48, 139, 0x5F08)
SunsetPiece = PuzzlePieceToken(183, "Sunset Piece", "Sunset", 48, 140, 0x5F0A)


def all_puzzle_piece_tokens() -> list[PuzzlePieceToken]:
    """The six tokens, in puzzle order (the order of the puzzles in 15jigsaw.bin and the Journal)."""
    return [AwakeningPiece, HeartPiece, DualityPiece, FrontierPiece, DaylightPiece, SunsetPiece]


def token_for_puzzle(puzzle: str) -> PuzzlePieceToken:
    return next(token for token in all_puzzle_piece_tokens() if token.puzzle == puzzle)

from dataclasses import dataclass, field

from List.configDict import itemType
from List.inventory.item import InventoryItem


@dataclass(frozen=True)
class PuzzlePieceToken(InventoryItem):
    id: int
    name: str
    puzzle: str
    piece_count: int
    inventory_slot: int
    name_message_id: int  # sys.bar ID of the name; the description is the ID after it
    type: itemType = field(init=False, default=itemType.PIECE)


AwakeningPiece = PuzzlePieceToken(178, "Awakening Piece", "Awakening", 12, 135, 0x5F00)
HeartPiece = PuzzlePieceToken(179, "Heart Piece", "Heart", 12, 136, 0x5F02)
DualityPiece = PuzzlePieceToken(180, "Duality Piece", "Duality", 12, 137, 0x5F04)
FrontierPiece = PuzzlePieceToken(181, "Frontier Piece", "Frontier", 12, 138, 0x5F06)
DaylightPiece = PuzzlePieceToken(182, "Daylight Piece", "Daylight", 48, 139, 0x5F08)
SunsetPiece = PuzzlePieceToken(183, "Sunset Piece", "Sunset", 48, 140, 0x5F0A)


def all_puzzle_piece_tokens() -> list[PuzzlePieceToken]:
    return [AwakeningPiece, HeartPiece, DualityPiece, FrontierPiece, DaylightPiece, SunsetPiece]


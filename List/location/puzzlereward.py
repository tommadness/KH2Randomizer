from enum import StrEnum

from Class.newLocationClass import KH2Location
from List.configDict import locationType, locationCategory, itemType
from List.inventory import pieces
from List.location.graph import DefaultLogicGraph, RequirementEdge, LocationGraphBuilder, START_NODE
from Module.itemPlacementRestriction import ItemPlacementHelpers


class NodeId(StrEnum):
    AwakeningPuzzle = "Awakening Puzzle"
    HeartPuzzle = "Heart Puzzle"
    DualityPuzzle = "Duality Puzzle"
    FrontierPuzzle = "Frontier Puzzle"
    DaylightPuzzle = "Daylight Puzzle"
    SunsetPuzzle = "Sunset Puzzle"


class CheckLocation(StrEnum):
    AwakeningApBoost = "Awakening (AP Boost)"
    HeartSerenityCrystal = "Heart (Serenity Crystal)"
    DualityRareDocument = "Duality (Rare Document)"
    FrontierManifestIllusion = "Frontier (Manifest Illusion)"
    DaylightExecutivesRing = "Daylight (Executive's Ring)"
    SunsetGrandRibbon = "Sunset (Grand Ribbon)"

class PuzzleLogicGraph(DefaultLogicGraph):
    def __init__(self,reverse_rando,keyblades_unlock_chests):
        DefaultLogicGraph.__init__(self,NodeId)

        # Each piece location has the logic for reaching it, so a reward only needs all of its puzzle's pieces
        for node_id, token in [
            (NodeId.AwakeningPuzzle, pieces.AwakeningPiece),
            (NodeId.HeartPuzzle, pieces.HeartPiece),
            (NodeId.DualityPuzzle, pieces.DualityPiece),
            (NodeId.FrontierPuzzle, pieces.FrontierPiece),
            (NodeId.DaylightPuzzle, pieces.DaylightPiece),
            (NodeId.SunsetPuzzle, pieces.SunsetPiece),
        ]:
            self.logic[START_NODE][node_id] = ItemPlacementHelpers.need_all_puzzle_pieces(token)


def puzzle_reward(
    loc_id: int, description: str, invalid_checks: list[itemType]
) -> KH2Location:
    return KH2Location(
        LocationId=loc_id,
        Description=description,
        LocationCategory=locationCategory.CREATION,
        LocationTypes=[locationType.Puzzle, locationType.Creations],
        InvalidChecks=invalid_checks,
    )


def make_graph(graph: LocationGraphBuilder):
    puzzle_logic = PuzzleLogicGraph(graph.reverse_rando,graph.keyblades_unlock_chests)
    graph.add_logic(puzzle_logic)
    awakening = graph.add_location(
        NodeId.AwakeningPuzzle,
        [
            puzzle_reward(
                0, CheckLocation.AwakeningApBoost, invalid_checks=[itemType.REPORT]
            ),
        ],
    )
    heart = graph.add_location(
        NodeId.HeartPuzzle,
        [
            puzzle_reward(
                1, CheckLocation.HeartSerenityCrystal, invalid_checks=[itemType.REPORT]
            ),
        ],
    )
    duality = graph.add_location(
        NodeId.DualityPuzzle,
        [
            puzzle_reward(
                2, CheckLocation.DualityRareDocument, invalid_checks=[itemType.REPORT]
            ),
        ],
    )
    frontier = graph.add_location(
        NodeId.FrontierPuzzle,
        [
            puzzle_reward(
                3,
                CheckLocation.FrontierManifestIllusion,
                invalid_checks=[itemType.REPORT],
            ),
        ],
    )
    daylight = graph.add_location(
        NodeId.DaylightPuzzle,
        [
            puzzle_reward(
                4,
                CheckLocation.DaylightExecutivesRing,
                invalid_checks=[itemType.TORN_PAGE, itemType.REPORT],
            ),
        ],
    )
    sunset = graph.add_location(
        NodeId.SunsetPuzzle,
        [
            puzzle_reward(
                5, CheckLocation.SunsetGrandRibbon, invalid_checks=[itemType.REPORT]
            ),
        ],
    )
    graph.add_edge(START_NODE, awakening)
    graph.add_edge(START_NODE, heart)
    graph.add_edge(START_NODE, duality)
    graph.add_edge(START_NODE, frontier)
    graph.add_edge(START_NODE, daylight)
    graph.add_edge(START_NODE, sunset)
from enum import StrEnum

from List.configDict import locationType
from List.inventory import magic, keyblade, misc, pieces
from List.location.graph import DefaultLogicGraph, RequirementEdge, chest, popup, hybrid_bonus, stat_bonus, LocationGraphBuilder, \
    START_NODE, puzzle_piece
from Module.itemPlacementRestriction import ItemPlacementHelpers


class NodeId(StrEnum):
    Gorge = "Gorge"
    GorgeChests = "Gorge Chests"
    ElephantGraveyard = "Elephant Graveyard"
    ElephantGraveyardChests = "Elephant Graveyard Chests"
    PrideRock = "Pride Rock"
    PrideRockChests = "Pride Rock Chests"
    WildebeestValley = "Wildebeest Valley"
    WildebeestValleyChests = "Wildebeest Valley Chests"
    Wastelands = "Wastelands"
    WastelandsChests = "Wastelands Chests"
    Jungle = "Jungle"
    JungleChests = "Jungle Chests"
    Oasis = "Oasis"
    OasisChests = "Oasis Chests"
    CircleOfLife = "Circle of Life"
    Hyenas1Bonus = "Hyenas 1 Bonus"
    Scar = "Scar"
    Hyenas2Bonus = "Hyenas 2 Bonus"
    Groundshaker = "Groundshaker"
    DataSaix = "Data Saix"
    WastelandsDaylightPiece1 = "Wastelands Puzzle Piece (Daylight #1)"
    WildebeestValleyDaylightPiece2 = "Wildebeest Valley Puzzle Piece (Daylight #2)"
    WastelandsDaylightPiece3 = "Wastelands Puzzle Piece (Daylight #3)"
    OasisDaylightPiece4 = "Oasis Puzzle Piece (Daylight #4)"
    KingsDenDaylightPiece18 = "The King's Den Puzzle Piece (Daylight #18)"
    ElephantGraveyardDaylightPiece30 = "Elephant Graveyard Puzzle Piece (Daylight #30)"
    ElephantGraveyardDaylightPiece42 = "Elephant Graveyard Puzzle Piece (Daylight #42)"
    JungleDaylightPiece47 = "Jungle Puzzle Piece (Daylight #47)"
    WildebeestValleyDaylightPiece48 = "Wildebeest Valley Puzzle Piece (Daylight #48)"
    PrideRockSunsetPiece29 = "Pride Rock Puzzle Piece (Sunset #29)"


class CheckLocation(StrEnum):
    GorgeSavannahMap = "Gorge Savannah Map"
    GorgeDarkGem = "Gorge Dark Gem"
    GorgeMyhtrilStone = "Gorge Mythril Stone"
    ElephantGraveyardFrostGem = "Elephant Graveyard Frost Gem"
    ElephantGraveyardMythrilStone = "Elephant Graveyard Mythril Stone"
    ElephantGraveyardBrightStone = "Elephant Graveyard Bright Stone"
    ElephantGraveyardApBoost = "Elephant Graveyard AP Boost"
    ElephantGraveyardMythrilShard = "Elephant Graveyard Mythril Shard"
    PrideRockMap = "Pride Rock Map"
    PrideRockMythrilStone = "Pride Rock Mythril Stone"
    PrideRockSerenityCrystal = "Pride Rock Serenity Crystal"
    WildebeestValleyEnergyStone = "Wildebeest Valley Energy Stone"
    WildebeestValleyApBoost = "Wildebeest Valley AP Boost"
    WildebeestValleyMythrilGem = "Wildebeest Valley Mythril Gem"
    WildebeestValleyMythrilStone = "Wildebeest Valley Mythril Stone"
    WildebeestValleyLucidGem = "Wildebeest Valley Lucid Gem"
    WastelandsMythrilShard = "Wastelands Mythril Shard"
    WastelandsSerenityGem = "Wastelands Serenity Gem"
    WastelandsMythrilStone = "Wastelands Mythril Stone"
    JungleSerenityGem = "Jungle Serenity Gem"
    JungleMythrilStone = "Jungle Mythril Stone"
    JungleSerenityCrystal = "Jungle Serenity Crystal"
    OasisMap = "Oasis Map"
    OasisTornPages = "Oasis Torn Pages"
    OasisApBoost = "Oasis AP Boost"
    CircleOfLife = "Circle of Life"
    Hyenas1 = "Hyenas 1"
    Scar = "Scar"
    ScarFireElement = "Scar Fire Element"
    Hyenas2 = "Hyenas 2"
    Groundshaker = "Groundshaker"
    DataSaix = "Saix (Data) Defense Boost"
    WastelandsDaylightPiece1 = "Wastelands Puzzle Piece (Daylight #1)"
    WildebeestValleyDaylightPiece2 = "Wildebeest Valley Puzzle Piece (Daylight #2)"
    WastelandsDaylightPiece3 = "Wastelands Puzzle Piece (Daylight #3)"
    OasisDaylightPiece4 = "Oasis Puzzle Piece (Daylight #4)"
    KingsDenDaylightPiece18 = "The King's Den Puzzle Piece (Daylight #18)"
    ElephantGraveyardDaylightPiece30 = "Elephant Graveyard Puzzle Piece (Daylight #30)"
    ElephantGraveyardDaylightPiece42 = "Elephant Graveyard Puzzle Piece (Daylight #42)"
    JungleDaylightPiece47 = "Jungle Puzzle Piece (Daylight #47)"
    WildebeestValleyDaylightPiece48 = "Wildebeest Valley Puzzle Piece (Daylight #48)"
    PrideRockSunsetPiece29 = "Pride Rock Puzzle Piece (Sunset #29)"

class PLLogicGraph(DefaultLogicGraph):
    def __init__(self,reverse_rando,keyblade_unlocks):
        DefaultLogicGraph.__init__(self,NodeId)
        keyblade_lambda = lambda inv : not keyblade_unlocks or ItemPlacementHelpers.need_pl_keyblade(inv)
        self.logic[NodeId.Gorge][NodeId.GorgeChests] = keyblade_lambda
        self.logic[NodeId.ElephantGraveyard][NodeId.ElephantGraveyardChests] = keyblade_lambda
        self.logic[NodeId.PrideRock][NodeId.PrideRockChests] = keyblade_lambda
        self.logic[NodeId.WildebeestValley][NodeId.WildebeestValleyChests] = keyblade_lambda
        self.logic[NodeId.Wastelands][NodeId.WastelandsChests] = keyblade_lambda
        self.logic[NodeId.Jungle][NodeId.JungleChests] = keyblade_lambda
        self.logic[NodeId.Oasis][NodeId.OasisChests] = keyblade_lambda
        if not reverse_rando:
            self.logic[START_NODE][NodeId.Gorge] = ItemPlacementHelpers.pl1_check
            self.logic[NodeId.Scar][NodeId.Hyenas2Bonus] = ItemPlacementHelpers.pl2_check
        else:
            self.logic[START_NODE][NodeId.PrideRock] = ItemPlacementHelpers.pl1_check
            self.logic[NodeId.Groundshaker][NodeId.Gorge] = ItemPlacementHelpers.pl2_check
           

def make_graph(graph: LocationGraphBuilder):
    pl = locationType.PL
    keyblades_unlock_chests = graph.is_world_keyblade_locked(pl)
    pl_logic = PLLogicGraph(graph.reverse_rando,keyblades_unlock_chests)
    graph.add_logic(pl_logic)

    gorge_chests = graph.add_location(NodeId.GorgeChests, [
        chest(492, CheckLocation.GorgeSavannahMap, pl),
        chest(404, CheckLocation.GorgeDarkGem, pl),
        chest(405, CheckLocation.GorgeMyhtrilStone, pl),
    ])
    gorge = graph.add_location(NodeId.Gorge, [])
    elephant_graveyard_chests = graph.add_location(NodeId.ElephantGraveyardChests, [
        chest(401, CheckLocation.ElephantGraveyardFrostGem, pl),
        chest(402, CheckLocation.ElephantGraveyardMythrilStone, pl),
        chest(403, CheckLocation.ElephantGraveyardBrightStone, pl),
        chest(508, CheckLocation.ElephantGraveyardApBoost, pl),
        chest(509, CheckLocation.ElephantGraveyardMythrilShard, pl),
    ])
    elephant_graveyard = graph.add_location(NodeId.ElephantGraveyard, [])
    pride_rock_chests = graph.add_location(NodeId.PrideRockChests, [
        chest(418, CheckLocation.PrideRockMap, pl),
        chest(392, CheckLocation.PrideRockMythrilStone, pl),
        chest(393, CheckLocation.PrideRockSerenityCrystal, pl),
    ])
    pride_rock = graph.add_location(NodeId.PrideRock, [])
    wildebeest_valley_chests = graph.add_location(NodeId.WildebeestValleyChests, [
        chest(396, CheckLocation.WildebeestValleyEnergyStone, pl),
        chest(397, CheckLocation.WildebeestValleyApBoost, pl),
        chest(398, CheckLocation.WildebeestValleyMythrilGem, pl),
        chest(399, CheckLocation.WildebeestValleyMythrilStone, pl),
        chest(400, CheckLocation.WildebeestValleyLucidGem, pl),
    ])
    wildebeest_valley = graph.add_location(NodeId.WildebeestValley, [])
    wastelands_chests = graph.add_location(NodeId.WastelandsChests, [
        chest(406, CheckLocation.WastelandsMythrilShard, pl),
        chest(407, CheckLocation.WastelandsSerenityGem, pl),
        chest(408, CheckLocation.WastelandsMythrilStone, pl),
    ])
    wastelands = graph.add_location(NodeId.Wastelands, [])
    jungle_chests = graph.add_location(NodeId.JungleChests, [
        chest(409, CheckLocation.JungleSerenityGem, pl),
        chest(410, CheckLocation.JungleMythrilStone, pl),
        chest(411, CheckLocation.JungleSerenityCrystal, pl),
    ])
    jungle = graph.add_location(NodeId.Jungle, [])
    oasis_chests = graph.add_location(NodeId.OasisChests, [
        chest(412, CheckLocation.OasisMap, pl),
        chest(493, CheckLocation.OasisTornPages, pl, vanilla=misc.TornPages),
        chest(413, CheckLocation.OasisApBoost, pl),
    ])
    oasis = graph.add_location(NodeId.Oasis, [])
    circle_of_life = graph.add_location(NodeId.CircleOfLife, [
        popup(264, CheckLocation.CircleOfLife, pl, vanilla=keyblade.CircleOfLife),
    ])
    hyenas_1_bonus = graph.add_location(NodeId.Hyenas1Bonus, [
        stat_bonus(49, CheckLocation.Hyenas1, pl),
    ])
    scar = graph.add_location(NodeId.Scar, [
        stat_bonus(29, CheckLocation.Scar, pl),
        popup(302, CheckLocation.ScarFireElement, pl, vanilla=magic.Fire),
    ])
    hyenas_2_bonus = graph.add_location(NodeId.Hyenas2Bonus, [
        stat_bonus(50, CheckLocation.Hyenas2, pl),
    ])
    groundshaker = graph.add_location(NodeId.Groundshaker, [
        hybrid_bonus(30, CheckLocation.Groundshaker, pl, vanilla=magic.Thunder),
    ])
    data_saix = graph.add_location(NodeId.DataSaix, [
        popup(556, CheckLocation.DataSaix, [pl, locationType.DataOrg]),
    ])

    graph.register_superboss(data_saix)
    
    graph.add_edge(gorge, gorge_chests)
    graph.add_edge(elephant_graveyard, elephant_graveyard_chests)
    graph.add_edge(pride_rock, pride_rock_chests)
    graph.add_edge(wildebeest_valley, wildebeest_valley_chests)
    graph.add_edge(wastelands, wastelands_chests)
    graph.add_edge(jungle, jungle_chests)
    graph.add_edge(oasis, oasis_chests)

    if not graph.reverse_rando:
        graph.add_edge(START_NODE, gorge)
        graph.add_edge(gorge, elephant_graveyard, RequirementEdge(battle=True))
        graph.add_edge(elephant_graveyard, pride_rock)
        graph.add_edge(pride_rock, wildebeest_valley)
        graph.add_edge(wildebeest_valley, wastelands)
        graph.add_edge(wastelands, jungle)
        graph.add_edge(jungle, oasis)
        graph.add_edge(oasis, circle_of_life)
        graph.add_edge(circle_of_life, hyenas_1_bonus, RequirementEdge(battle=True))
        graph.add_edge(hyenas_1_bonus, scar, RequirementEdge(battle=True))
        graph.add_edge(scar, hyenas_2_bonus, RequirementEdge(battle=True, req=ItemPlacementHelpers.pl2_check))
        graph.add_edge(hyenas_2_bonus, groundshaker, RequirementEdge(battle=True))
        graph.add_edge(groundshaker, data_saix, RequirementEdge(battle=True))
        graph.register_first_boss(scar)
        graph.register_last_story_boss(groundshaker)

        # Puzzle pieces (regular graph only for now)
        wastelands_daylight_piece_1 = graph.add_location(NodeId.WastelandsDaylightPiece1, [
            puzzle_piece(95, CheckLocation.WastelandsDaylightPiece1, pl, pieces.DaylightPiece),
        ])
        wildebeest_valley_daylight_piece_2 = graph.add_location(NodeId.WildebeestValleyDaylightPiece2, [
            puzzle_piece(91, CheckLocation.WildebeestValleyDaylightPiece2, pl, pieces.DaylightPiece),
        ])
        wastelands_daylight_piece_3 = graph.add_location(NodeId.WastelandsDaylightPiece3, [
            puzzle_piece(96, CheckLocation.WastelandsDaylightPiece3, pl, pieces.DaylightPiece),
        ])
        oasis_daylight_piece_4 = graph.add_location(NodeId.OasisDaylightPiece4, [
            puzzle_piece(98, CheckLocation.OasisDaylightPiece4, pl, pieces.DaylightPiece),
        ])
        kings_den_daylight_piece_18 = graph.add_location(NodeId.KingsDenDaylightPiece18, [
            puzzle_piece(90, CheckLocation.KingsDenDaylightPiece18, pl, pieces.DaylightPiece),
        ])
        elephant_graveyard_daylight_piece_30 = graph.add_location(NodeId.ElephantGraveyardDaylightPiece30, [
            puzzle_piece(93, CheckLocation.ElephantGraveyardDaylightPiece30, pl, pieces.DaylightPiece),
        ])
        elephant_graveyard_daylight_piece_42 = graph.add_location(NodeId.ElephantGraveyardDaylightPiece42, [
            puzzle_piece(94, CheckLocation.ElephantGraveyardDaylightPiece42, pl, pieces.DaylightPiece),
        ])
        jungle_daylight_piece_47 = graph.add_location(NodeId.JungleDaylightPiece47, [
            puzzle_piece(97, CheckLocation.JungleDaylightPiece47, pl, pieces.DaylightPiece),
        ])
        wildebeest_valley_daylight_piece_48 = graph.add_location(NodeId.WildebeestValleyDaylightPiece48, [
            puzzle_piece(92, CheckLocation.WildebeestValleyDaylightPiece48, pl, pieces.DaylightPiece),
        ])
        pride_rock_sunset_piece_29 = graph.add_location(NodeId.PrideRockSunsetPiece29, [
            puzzle_piece(89, CheckLocation.PrideRockSunsetPiece29, pl, pieces.SunsetPiece),
        ])
        graph.add_edge(wastelands, wastelands_daylight_piece_1)
        graph.add_edge(wildebeest_valley, wildebeest_valley_daylight_piece_2)
        graph.add_edge(wastelands, wastelands_daylight_piece_3)
        graph.add_edge(oasis, oasis_daylight_piece_4)
        graph.add_edge(pride_rock, kings_den_daylight_piece_18)
        graph.add_edge(elephant_graveyard, elephant_graveyard_daylight_piece_30)
        graph.add_edge(elephant_graveyard, elephant_graveyard_daylight_piece_42)
        graph.add_edge(jungle, jungle_daylight_piece_47)
        graph.add_edge(wildebeest_valley, wildebeest_valley_daylight_piece_48)
        graph.add_edge(pride_rock, pride_rock_sunset_piece_29)
    else:
        graph.add_edge(START_NODE, pride_rock)
        graph.add_edge(pride_rock, elephant_graveyard)
        graph.add_edge(elephant_graveyard, hyenas_2_bonus, RequirementEdge(battle=True))
        graph.add_edge(hyenas_2_bonus, wildebeest_valley)
        graph.add_edge(wildebeest_valley, wastelands)
        graph.add_edge(wastelands, jungle)
        graph.add_edge(jungle, groundshaker, RequirementEdge(battle=True))
        graph.add_edge(groundshaker, gorge, RequirementEdge(req=ItemPlacementHelpers.pl2_check))
        graph.add_edge(gorge, oasis, RequirementEdge(battle=True))
        graph.add_edge(oasis, circle_of_life)
        graph.add_edge(circle_of_life, hyenas_1_bonus, RequirementEdge(battle=True))
        graph.add_edge(hyenas_1_bonus, scar, RequirementEdge(battle=True))
        graph.add_edge(scar, data_saix, RequirementEdge(battle=True))
        graph.register_first_boss(groundshaker)
        graph.register_last_story_boss(scar)

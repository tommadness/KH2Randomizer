from enum import StrEnum

from List.configDict import locationType, itemType
from List.inventory import magic, keyblade, ability, misc, pieces
from List.location.graph import DefaultLogicGraph, RequirementEdge, chest, popup, hybrid_bonus, stat_bonus, LocationGraphBuilder, \
    START_NODE, puzzle_piece
from Module.itemPlacementRestriction import ItemPlacementHelpers


class NodeId(StrEnum):
    Graveyard = "Graveyard"
    GraveyardChests = "Graveyard Chests"
    FinklesteinsLab = "Finklestein's Lab"
    FinklesteinsLabChests = "Finklestein's Lab Chests"
    TownSquare = "Town Square"
    TownSquareChests = "Town Square Chests"
    Hinterlands = "Hinterlands"
    HinterlandsChests = "Hinterlands Chests"
    CandyCaneLane = "Candy Cane Lane"
    CandyCaneLaneChests = "Candy Cane Lane Chests"
    SantasHouse = "Santa's House"
    SantasHouseChests = "Santa's House Chests"
    PrisonKeeper = "Prison Keeper"
    OogieBoogie = "Oogie Boogie"
    LockShockBarrel = "Lock, Shock, and Barrel"
    Presents = "Presents"
    DecoyPresentMinigame = "Decoy Present Minigame"
    Experiment = "Experiment"
    Vexen = "AS Vexen"
    DataVexen = "Data Vexen"
    HinterlandsDualityPiece2 = "Hinterlands Puzzle Piece (Duality #2)"
    TownSquareDualityPiece8 = "Halloween Town Square Puzzle Piece (Duality #8)"
    SantasHouseFrontierPiece2 = "Santa's House Puzzle Piece (Frontier #2)"
    YuletideHillDaylightPiece12 = "Yuletide Hill Puzzle Piece (Daylight #12)"
    SantasHouseDaylightPiece21 = "Santa's House Puzzle Piece (Daylight #21)"
    ShippingAndReceivingDaylightPiece44 = "Toy Factory: Shipping and Receiving Puzzle Piece (Daylight #44)"
    CurlyHillSunsetPiece21 = "Curly Hill Puzzle Piece (Sunset #21)"
    ShippingAndReceivingSunsetPiece25 = "Toy Factory: Shipping and Receiving Puzzle Piece (Sunset #25)"


class CheckLocation(StrEnum):
    GraveyardMythrilShard = "Graveyard Mythril Shard"
    GraveyardSerenityGem = "Graveyard Serenity Gem"
    FinklesteinsLabHalloweenTownMap = "Finklestein's Lab Halloween Town Map"
    TownSquareMythrilStone = "Town Square Mythril Stone"
    TownSquareEnergyShard = "Town Square Energy Shard"
    HinterlandsLightningShard = "Hinterlands Lightning Shard"
    HinterlandsMythrilStone = "Hinterlands Mythril Stone"
    HinterlandsApBoost = "Hinterlands AP Boost"
    CandyCaneLaneMegaPotion = "Candy Cane Lane Mega-Potion"
    CandyCaneLaneMythrilGem = "Candy Cane Lane Mythril Gem"
    CandyCaneLaneLightningStone = "Candy Cane Lane Lightning Stone"
    CandyCaneLaneMythrilStone = "Candy Cane Lane Mythril Stone"
    SantasHouseChristmasTownMap = "Santa's House Christmas Town Map"
    SantasHouseApBoost = "Santa's House AP Boost"
    PrisonKeeper = "Prison Keeper"
    OogieBoogie = "Oogie Boogie"
    OogieMagnetElement = "Oogie Boogie Magnet Element"
    LockShockBarrel = "Lock, Shock, and Barrel"
    Present = "Present"
    DecoyPresents = "Decoy Presents"
    Experiment = "Experiment"
    DecisivePumpkin = "Decisive Pumpkin"
    VexenBonus = "Vexen Bonus"
    VexenRoadToDiscovery = "Vexen (AS) Road to Discovery"
    DataVexen = "Vexen (Data) Lost Illusion"
    HinterlandsDualityPiece2 = "Hinterlands Puzzle Piece (Duality #2)"
    TownSquareDualityPiece8 = "Halloween Town Square Puzzle Piece (Duality #8)"
    SantasHouseFrontierPiece2 = "Santa's House Puzzle Piece (Frontier #2)"
    YuletideHillDaylightPiece12 = "Yuletide Hill Puzzle Piece (Daylight #12)"
    SantasHouseDaylightPiece21 = "Santa's House Puzzle Piece (Daylight #21)"
    ShippingAndReceivingDaylightPiece44 = "Toy Factory: Shipping and Receiving Puzzle Piece (Daylight #44)"
    CurlyHillSunsetPiece21 = "Curly Hill Puzzle Piece (Sunset #21)"
    ShippingAndReceivingSunsetPiece25 = "Toy Factory: Shipping and Receiving Puzzle Piece (Sunset #25)"

class HTLogicGraph(DefaultLogicGraph):
    def __init__(self,reverse_rando,keyblade_unlocks):
        DefaultLogicGraph.__init__(self,NodeId)
        keyblade_lambda = lambda inv : not keyblade_unlocks or ItemPlacementHelpers.need_ht_keyblade(inv)
        self.logic[NodeId.Graveyard][NodeId.GraveyardChests] = keyblade_lambda
        self.logic[NodeId.FinklesteinsLab][NodeId.FinklesteinsLabChests] = keyblade_lambda
        self.logic[NodeId.TownSquare][NodeId.TownSquareChests] = keyblade_lambda
        self.logic[NodeId.Hinterlands][NodeId.HinterlandsChests] = keyblade_lambda
        self.logic[NodeId.CandyCaneLane][NodeId.CandyCaneLaneChests] = keyblade_lambda
        self.logic[NodeId.SantasHouse][NodeId.SantasHouseChests] = keyblade_lambda
        if not reverse_rando:
            self.logic[START_NODE][NodeId.Graveyard] = ItemPlacementHelpers.ht1_check
            self.logic[NodeId.OogieBoogie][NodeId.LockShockBarrel] = ItemPlacementHelpers.ht2_check

            self.logic[NodeId.TownSquare][NodeId.TownSquareDualityPiece8] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=2)
            self.logic[NodeId.OogieBoogie][NodeId.CurlyHillSunsetPiece21] = \
                ItemPlacementHelpers.need_growth_levels(aerial_dodge=1, glide=3)
            self.logic[NodeId.PrisonKeeper][NodeId.ShippingAndReceivingSunsetPiece25] = \
                ItemPlacementHelpers.need_growth_levels(aerial_dodge=2)
        else:
            self.logic[START_NODE][NodeId.SantasHouse] = ItemPlacementHelpers.ht1_check
            self.logic[NodeId.Vexen][NodeId.FinklesteinsLab] = ItemPlacementHelpers.ht2_check

def make_graph(graph: LocationGraphBuilder):
    ht = locationType.HT
    keyblades_unlock_chests = graph.is_world_keyblade_locked(ht)
    ht_logic = HTLogicGraph(graph.reverse_rando,keyblades_unlock_chests)
    graph.add_logic(ht_logic)

    finklesteins_lab_chests = graph.add_location(NodeId.FinklesteinsLabChests, [
        chest(211, CheckLocation.FinklesteinsLabHalloweenTownMap, ht),
    ])
    finklesteins_lab = graph.add_location(NodeId.FinklesteinsLab, [])
    graveyard_chests = graph.add_location(NodeId.GraveyardChests, [
        chest(53, CheckLocation.GraveyardMythrilShard, ht),
        chest(212, CheckLocation.GraveyardSerenityGem, ht),
    ])
    graveyard = graph.add_location(NodeId.Graveyard, [])
    town_square_chests = graph.add_location(NodeId.TownSquareChests, [
        chest(209, CheckLocation.TownSquareMythrilStone, ht),
        chest(210, CheckLocation.TownSquareEnergyShard, ht),
    ])
    town_square = graph.add_location(NodeId.TownSquare, [])
    hinterlands_chests = graph.add_location(NodeId.HinterlandsChests, [
        chest(54, CheckLocation.HinterlandsLightningShard, ht),
        chest(213, CheckLocation.HinterlandsMythrilStone, ht),
        chest(214, CheckLocation.HinterlandsApBoost, ht),
    ])
    hinterlands = graph.add_location(NodeId.Hinterlands, [])
    candy_cane_lane_chests = graph.add_location(NodeId.CandyCaneLaneChests, [
        chest(55, CheckLocation.CandyCaneLaneMegaPotion, ht),
        chest(56, CheckLocation.CandyCaneLaneMythrilGem, ht),
        chest(216, CheckLocation.CandyCaneLaneLightningStone, ht),
        chest(217, CheckLocation.CandyCaneLaneMythrilStone, ht),
    ])
    candy_cane_lane = graph.add_location(NodeId.CandyCaneLane, [])
    santas_house_chests = graph.add_location(NodeId.SantasHouseChests, [
        chest(57, CheckLocation.SantasHouseChristmasTownMap, ht, invalid_checks=[itemType.GAUGE]),
        chest(58, CheckLocation.SantasHouseApBoost, ht, invalid_checks=[itemType.GAUGE]),
    ])
    santas_house = graph.add_location(NodeId.SantasHouse, [])
    prison_keeper = graph.add_location(NodeId.PrisonKeeper, [
        hybrid_bonus(18, CheckLocation.PrisonKeeper, ht, vanilla=ability.FlashStep),
    ])
    oogie_boogie = graph.add_location(NodeId.OogieBoogie, [
        stat_bonus(19, CheckLocation.OogieBoogie, ht),
        popup(301, CheckLocation.OogieMagnetElement, ht, vanilla=magic.Magnet),
    ])
    lock_shock_barrel = graph.add_location(NodeId.LockShockBarrel, [
        stat_bonus(40, CheckLocation.LockShockBarrel, ht),
    ])
    presents = graph.add_location(NodeId.Presents, [
        popup(297, CheckLocation.Present, ht, vanilla=misc.Present),
    ])
    decoy_present_minigame = graph.add_location(NodeId.DecoyPresentMinigame, [
        popup(298, CheckLocation.DecoyPresents, ht, vanilla=misc.DecoyPresents),
    ])
    experiment = graph.add_location(NodeId.Experiment, [
        stat_bonus(20, CheckLocation.Experiment, ht),
        popup(275, CheckLocation.DecisivePumpkin, ht, vanilla=keyblade.DecisivePumpkin),
    ])
    vexen = graph.add_location(NodeId.Vexen, [
        stat_bonus(64, CheckLocation.VexenBonus, [ht, locationType.AS]),
        popup(544, CheckLocation.VexenRoadToDiscovery, [ht, locationType.AS]),
    ])
    data_vexen = graph.add_location(NodeId.DataVexen, [
        popup(549, CheckLocation.DataVexen, [ht, locationType.DataOrg]),
    ])

    graph.register_superboss(data_vexen)
    
    graph.add_edge(finklesteins_lab, finklesteins_lab_chests)
    graph.add_edge(graveyard, graveyard_chests)
    graph.add_edge(town_square, town_square_chests)
    graph.add_edge(hinterlands, hinterlands_chests)
    graph.add_edge(candy_cane_lane, candy_cane_lane_chests)
    graph.add_edge(santas_house, santas_house_chests)

    if not graph.reverse_rando:
        graph.add_edge(START_NODE, graveyard)
        graph.add_edge(graveyard, finklesteins_lab)
        graph.add_edge(finklesteins_lab, town_square)
        graph.add_edge(town_square, hinterlands)
        graph.add_edge(hinterlands, candy_cane_lane, RequirementEdge(battle=True))
        graph.add_edge(candy_cane_lane, santas_house)
        graph.add_edge(santas_house, prison_keeper, RequirementEdge(battle=True))
        graph.add_edge(prison_keeper, oogie_boogie, RequirementEdge(battle=True))
        graph.add_edge(oogie_boogie, lock_shock_barrel,
                       RequirementEdge(battle=True))
        graph.add_edge(lock_shock_barrel, presents, RequirementEdge(battle=True))
        graph.add_edge(presents, decoy_present_minigame)
        graph.add_edge(decoy_present_minigame, experiment, RequirementEdge(battle=True))
        graph.add_edge(experiment, vexen, RequirementEdge(battle=True))
        graph.add_edge(vexen, data_vexen)
        graph.register_first_boss(oogie_boogie)
        graph.register_last_story_boss(experiment)
        graph.register_superboss(vexen)

        # Puzzle pieces (regular graph only for now)
        hinterlands_duality_piece_2 = graph.add_location(NodeId.HinterlandsDualityPiece2, [
            puzzle_piece(117, CheckLocation.HinterlandsDualityPiece2, ht, pieces.DualityPiece),
        ])
        town_square_duality_piece_8 = graph.add_location(NodeId.TownSquareDualityPiece8, [
            puzzle_piece(115, CheckLocation.TownSquareDualityPiece8, ht, pieces.DualityPiece),
        ])
        santas_house_frontier_piece_2 = graph.add_location(NodeId.SantasHouseFrontierPiece2, [
            puzzle_piece(120, CheckLocation.SantasHouseFrontierPiece2, ht, pieces.FrontierPiece),
        ])
        yuletide_hill_daylight_piece_12 = graph.add_location(NodeId.YuletideHillDaylightPiece12, [
            puzzle_piece(118, CheckLocation.YuletideHillDaylightPiece12, ht, pieces.DaylightPiece),
        ])
        santas_house_daylight_piece_21 = graph.add_location(NodeId.SantasHouseDaylightPiece21, [
            puzzle_piece(119, CheckLocation.SantasHouseDaylightPiece21, ht, pieces.DaylightPiece),
        ])
        shipping_and_receiving_daylight_piece_44 = graph.add_location(NodeId.ShippingAndReceivingDaylightPiece44, [
            puzzle_piece(121, CheckLocation.ShippingAndReceivingDaylightPiece44, ht, pieces.DaylightPiece),
        ])
        curly_hill_sunset_piece_21 = graph.add_location(NodeId.CurlyHillSunsetPiece21, [
            puzzle_piece(116, CheckLocation.CurlyHillSunsetPiece21, ht, pieces.SunsetPiece),
        ])
        shipping_and_receiving_sunset_piece_25 = graph.add_location(NodeId.ShippingAndReceivingSunsetPiece25, [
            puzzle_piece(122, CheckLocation.ShippingAndReceivingSunsetPiece25, ht, pieces.SunsetPiece),
        ])
        graph.add_edge(hinterlands, hinterlands_duality_piece_2)
        graph.add_edge(town_square, town_square_duality_piece_8)
        graph.add_edge(santas_house, santas_house_frontier_piece_2)
        graph.add_edge(candy_cane_lane, yuletide_hill_daylight_piece_12)
        graph.add_edge(santas_house, santas_house_daylight_piece_21)
        graph.add_edge(prison_keeper, shipping_and_receiving_daylight_piece_44)
        graph.add_edge(oogie_boogie, curly_hill_sunset_piece_21)
        graph.add_edge(prison_keeper, shipping_and_receiving_sunset_piece_25)
    else:
        graph.add_edge(START_NODE, santas_house)
        graph.add_edge(santas_house, candy_cane_lane)
        graph.add_edge(candy_cane_lane, hinterlands)
        graph.add_edge(hinterlands, graveyard)
        graph.add_edge(graveyard, town_square)
        graph.add_edge(santas_house, lock_shock_barrel, RequirementEdge(battle=True))
        graph.add_edge(lock_shock_barrel, presents, RequirementEdge(battle=True))
        graph.add_edge(presents, decoy_present_minigame)
        graph.add_edge(decoy_present_minigame, experiment, RequirementEdge(battle=True))
        graph.add_edge(experiment, vexen, RequirementEdge(battle=True))
        graph.add_edge(vexen, finklesteins_lab)
        graph.add_edge(finklesteins_lab, prison_keeper, RequirementEdge(battle=True))
        graph.add_edge(prison_keeper, oogie_boogie, RequirementEdge(battle=True))
        graph.add_edge(oogie_boogie, data_vexen, RequirementEdge(battle=True))
        graph.register_first_boss(experiment)
        graph.register_last_story_boss(oogie_boogie)

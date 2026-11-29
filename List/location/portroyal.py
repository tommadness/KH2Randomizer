from enum import StrEnum

from List.configDict import locationType
from List.inventory import magic, keyblade, ability, misc, summon, report, pieces
from List.location.graph import DefaultLogicGraph, RequirementEdge, chest, popup, hybrid_bonus, stat_bonus, item_bonus, \
    LocationGraphBuilder, START_NODE, puzzle_piece
from Module.itemPlacementRestriction import ItemPlacementHelpers


class NodeId(StrEnum):
    Rampart = "Ramparts"
    RampartChests = "Ramparts Chests"
    PortRoyalTown = "PR Town"
    PortRoyalTownChests = "PR Town Chests"
    CaveMouth = "Cave Mouth"
    CaveMouthChests = "Cave Mouth Chests"
    IslaDeMuertaPopup = "Isla de Meurta Popup"
    BoatFight = "Boat Fight"
    BarrelsMinigame = "Barrels Minigame"
    PowderStore = "Powder Store"
    PowderStoreChests = "Powder Store Chests"
    MoonlightNook = "Moonlight Nook"
    MoonlightNookChests = "Moonlight Nook Chests"
    Barbossa = "Barbossa"
    GrimReaper1 = "Grim Reaper 1"
    InterceptorsHold = "Interceptor's Hold"
    InterceptorsHoldChests = "Interceptor's Hold Chests"
    SeadriftKeep = "Seadrift Keep"
    SeadriftKeepChests = "Seadrift Keep Chests"
    SeadriftRow = "Seadrift Row"
    SeadriftRowChests = "Seadrift Row Chests"
    CursedMedallionPopup = "Cursed Medallion Popup"
    GrimReaper2 = "Grim Reaper 2"
    DataLuxord = "Data Luxord"
    PowderStoreHeartPiece5 = "Isla de Muerta: Powder Store Puzzle Piece (Heart #5)"
    RampartHeartPiece7 = "Rampart Puzzle Piece (Heart #7)"
    PowderStoreDualityPiece4 = "Isla de Muerta: Powder Store Puzzle Piece (Duality #4)"
    TownDualityPiece11 = "Town Puzzle Piece (Duality #11)"
    TownFrontierPiece7 = "Town Puzzle Piece (Frontier #7)"
    SeadriftKeepDaylightPiece33 = "Ship Graveyard: Seadrift Keep Puzzle Piece (Daylight #33)"
    CaptainsStateroomDaylightPiece36 = "The Black Pearl: Captain's Stateroom Puzzle Piece (Daylight #36)"
    BlackPearlDaylightPiece39 = "The Black Pearl Puzzle Piece (Daylight #39)"
    BlackPearlDaylightPiece45 = "The Black Pearl Puzzle Piece (Daylight #45)"
    InterceptorsHoldSunsetPiece5 = "Ship Graveyard: The Interceptor's Hold Puzzle Piece (Sunset #5)"
    SeadriftKeepSunsetPiece33 = "Ship Graveyard: Seadrift Keep Puzzle Piece (Sunset #33)"
    SeadriftRowSunsetPiece39 = "Ship Graveyard: Seadrift Row Puzzle Piece (Sunset #39)"
    HarborSunsetPiece42 = "Harbor Puzzle Piece (Sunset #42)"


class CheckLocation(StrEnum):
    RampartNavalMap = "Rampart Naval Map"
    RampartMythrilStone = "Rampart Mythril Stone"
    RampartDarkShard = "Rampart Dark Shard"
    TownDarkStone = "Town Dark Stone"
    TownApBoost = "Town AP Boost"
    TownMythrilShard = "Town Mythril Shard"
    TownMythrilGem = "Town Mythril Gem"
    CaveMouthBrightShard = "Cave Mouth Bright Shard"
    CaveMouthMythrilShard = "Cave Mouth Mythril Shard"
    IslaDeMuertaMap = "Isla de Muerta Map"
    BoatFight = "Boat Fight"
    InterceptorBarrels = "Interceptor Barrels"
    PowderStoreApBoost1 = "Powder Store AP Boost (1)"
    PowderStoreApBoost2 = "Powder Store AP Boost (2)"
    MoonlightNookMythrilShard = "Moonlight Nook Mythril Shard"
    MoonlightNookSerenityGem = "Moonlight Nook Serenity Gem"
    MoonlightNookPowerStone = "Moonlight Nook Power Stone"
    Barbossa = "Barbossa"
    FollowTheWind = "Follow the Wind"
    GrimReaper1 = "Grim Reaper 1"
    InterceptorsHoldFeatherCharm = "Interceptor's Hold Feather Charm"
    SeadriftKeepApBoost = "Seadrift Keep AP Boost"
    SeadriftKeepOrichalcum = "Seadrift Keep Orichalcum"
    SeadriftKeepMeteorStaff = "Seadrift Keep Meteor Staff"
    SeadriftRowSerenityGem = "Seadrift Row Serenity Gem"
    SeadriftRowKingRecipe = "Seadrift Row King Recipe"
    SeadriftRowMythrilCrystal = "Seadrift Row Mythril Crystal"
    SeadriftRowCursedMedallion = "Seadrift Row Cursed Medallion"
    SeadriftRowShipGraveyardMap = "Seadrift Row Ship Graveyard Map"
    GrimReaper2 = "Grim Reaper 2"
    GrimReaper2SecretAnsemReport6 = "Secret Ansem Report 6"
    DataLuxordApBoost = "Luxord (Data) AP Boost"
    PowderStoreHeartPiece5 = "Isla de Muerta: Powder Store Puzzle Piece (Heart #5)"
    RampartHeartPiece7 = "Rampart Puzzle Piece (Heart #7)"
    PowderStoreDualityPiece4 = "Isla de Muerta: Powder Store Puzzle Piece (Duality #4)"
    TownDualityPiece11 = "Town Puzzle Piece (Duality #11)"
    TownFrontierPiece7 = "Town Puzzle Piece (Frontier #7)"
    SeadriftKeepDaylightPiece33 = "Ship Graveyard: Seadrift Keep Puzzle Piece (Daylight #33)"
    CaptainsStateroomDaylightPiece36 = "The Black Pearl: Captain's Stateroom Puzzle Piece (Daylight #36)"
    BlackPearlDaylightPiece39 = "The Black Pearl Puzzle Piece (Daylight #39)"
    BlackPearlDaylightPiece45 = "The Black Pearl Puzzle Piece (Daylight #45)"
    InterceptorsHoldSunsetPiece5 = "Ship Graveyard: The Interceptor's Hold Puzzle Piece (Sunset #5)"
    SeadriftKeepSunsetPiece33 = "Ship Graveyard: Seadrift Keep Puzzle Piece (Sunset #33)"
    SeadriftRowSunsetPiece39 = "Ship Graveyard: Seadrift Row Puzzle Piece (Sunset #39)"
    HarborSunsetPiece42 = "Harbor Puzzle Piece (Sunset #42)"

class PRLogicGraph(DefaultLogicGraph):
    def __init__(self,reverse_rando,keyblade_unlocks):
        DefaultLogicGraph.__init__(self,NodeId)
        keyblade_lambda = lambda inv : not keyblade_unlocks or ItemPlacementHelpers.need_pr_keyblade(inv)
        self.logic[NodeId.Rampart][NodeId.RampartChests] = keyblade_lambda
        self.logic[NodeId.PortRoyalTown][NodeId.PortRoyalTownChests] = keyblade_lambda
        self.logic[NodeId.CaveMouth][NodeId.CaveMouthChests] = keyblade_lambda
        self.logic[NodeId.PowderStore][NodeId.PowderStoreChests] = keyblade_lambda
        self.logic[NodeId.MoonlightNook][NodeId.MoonlightNookChests] = keyblade_lambda
        self.logic[NodeId.InterceptorsHold][NodeId.InterceptorsHoldChests] = keyblade_lambda
        self.logic[NodeId.SeadriftKeep][NodeId.SeadriftKeepChests] = keyblade_lambda
        self.logic[NodeId.SeadriftRow][NodeId.SeadriftRowChests] = keyblade_lambda
        if not reverse_rando:
            self.logic[START_NODE][NodeId.Rampart] = ItemPlacementHelpers.pr1_check
            self.logic[NodeId.Barbossa][NodeId.GrimReaper1] = ItemPlacementHelpers.pr2_check

            self.logic[NodeId.PortRoyalTown][NodeId.TownFrontierPiece7] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=2)
            self.logic[NodeId.Barbossa][NodeId.BlackPearlDaylightPiece39] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=3, aerial_dodge=2, glide=3)
            self.logic[NodeId.SeadriftKeep][NodeId.SeadriftKeepSunsetPiece33] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=2)
            self.logic[NodeId.PortRoyalTown][NodeId.HarborSunsetPiece42] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=3, aerial_dodge=3, glide=3)
        else:
            self.logic[START_NODE][NodeId.Rampart] = ItemPlacementHelpers.pr1_check
            self.logic[NodeId.GrimReaper2][NodeId.PortRoyalTown] = ItemPlacementHelpers.pr2_check
            

def make_graph(graph: LocationGraphBuilder):
    pr = locationType.PR
    keyblades_unlock_chests = graph.is_world_keyblade_locked(pr)
    pr_logic = PRLogicGraph(graph.reverse_rando,keyblades_unlock_chests)
    graph.add_logic(pr_logic)

    rampart_chests = graph.add_location(NodeId.RampartChests, [
        chest(70, CheckLocation.RampartNavalMap, pr),
        chest(219, CheckLocation.RampartMythrilStone, pr),
        chest(220, CheckLocation.RampartDarkShard, pr),
    ])
    rampart = graph.add_location(NodeId.Rampart, [])
    town_chests = graph.add_location(NodeId.PortRoyalTownChests, [
        chest(71, CheckLocation.TownDarkStone, pr),
        chest(72, CheckLocation.TownApBoost, pr),
        chest(73, CheckLocation.TownMythrilShard, pr),
        chest(221, CheckLocation.TownMythrilGem, pr),
    ])
    town = graph.add_location(NodeId.PortRoyalTown, [])
    cave_mouth_chests = graph.add_location(NodeId.CaveMouthChests, [
        chest(74, CheckLocation.CaveMouthBrightShard, pr),
        chest(223, CheckLocation.CaveMouthMythrilShard, pr),
    ])
    cave_mouth = graph.add_location(NodeId.CaveMouth, [])
    isla_de_muerta_popup = graph.add_location(NodeId.IslaDeMuertaPopup, [
        popup(329, CheckLocation.IslaDeMuertaMap, pr),
    ])
    boat_fight = graph.add_location(NodeId.BoatFight, [
        item_bonus(62, CheckLocation.BoatFight, pr, vanilla=ability.AerialSpiral),
    ])
    barrels_minigame = graph.add_location(NodeId.BarrelsMinigame, [
        stat_bonus(39, CheckLocation.InterceptorBarrels, pr),
    ])
    powder_store_chests = graph.add_location(NodeId.PowderStoreChests, [
        chest(369, CheckLocation.PowderStoreApBoost1, pr),
        chest(370, CheckLocation.PowderStoreApBoost2, pr),
    ])
    powder_store = graph.add_location(NodeId.PowderStore, [])
    moonlight_nook_chests = graph.add_location(NodeId.MoonlightNookChests, [
        chest(75, CheckLocation.MoonlightNookMythrilShard, pr),
        chest(224, CheckLocation.MoonlightNookSerenityGem, pr),
        chest(371, CheckLocation.MoonlightNookPowerStone, pr),
    ])
    moonlight_nook = graph.add_location(NodeId.MoonlightNook, [])
    barbossa = graph.add_location(NodeId.Barbossa, [
        hybrid_bonus(21, CheckLocation.Barbossa, pr, vanilla=ability.AerialFinish),
        popup(263, CheckLocation.FollowTheWind, pr, vanilla=keyblade.FollowTheWind),
    ])
    grim_reaper_1 = graph.add_location(NodeId.GrimReaper1, [
        item_bonus(59, CheckLocation.GrimReaper1, pr, vanilla=ability.HorizontalSlash),
    ])
    interceptors_hold_chests = graph.add_location(NodeId.InterceptorsHoldChests, [
        chest(252, CheckLocation.InterceptorsHoldFeatherCharm, pr, vanilla=summon.FeatherCharm),
    ])
    interceptors_hold = graph.add_location(NodeId.InterceptorsHold, [])
    seadrift_keep_chests = graph.add_location(NodeId.SeadriftKeepChests, [
        chest(76, CheckLocation.SeadriftKeepApBoost, pr),
        chest(225, CheckLocation.SeadriftKeepOrichalcum, pr),
        chest(372, CheckLocation.SeadriftKeepMeteorStaff, pr),
    ])
    seadrift_keep = graph.add_location(NodeId.SeadriftKeep, [])
    seadrift_row_chests = graph.add_location(NodeId.SeadriftRowChests, [
        chest(77, CheckLocation.SeadriftRowSerenityGem, pr),
        chest(78, CheckLocation.SeadriftRowKingRecipe, pr),
        chest(373, CheckLocation.SeadriftRowMythrilCrystal, pr),
    ])
    seadrift_row = graph.add_location(NodeId.SeadriftRow, [])
    cursed_medallion_popup = graph.add_location(NodeId.CursedMedallionPopup, [
        popup(296, CheckLocation.SeadriftRowCursedMedallion, pr, vanilla=misc.CursedMedallion),
        popup(331, CheckLocation.SeadriftRowShipGraveyardMap, pr),
    ])
    grim_reaper_2 = graph.add_location(NodeId.GrimReaper2, [
        item_bonus(22, CheckLocation.GrimReaper2, pr, vanilla=magic.Magnet),
        popup(530, CheckLocation.GrimReaper2SecretAnsemReport6, pr, vanilla=report.AnsemReport6),
    ])
    data_luxord = graph.add_location(NodeId.DataLuxord, [
        popup(557, CheckLocation.DataLuxordApBoost, [pr, locationType.DataOrg]),
    ])

    graph.register_superboss(data_luxord)
    
    graph.add_edge(rampart, rampart_chests)
    graph.add_edge(town, town_chests)
    graph.add_edge(cave_mouth, cave_mouth_chests)
    graph.add_edge(powder_store, powder_store_chests)
    graph.add_edge(moonlight_nook, moonlight_nook_chests)
    graph.add_edge(interceptors_hold, interceptors_hold_chests)
    graph.add_edge(seadrift_keep, seadrift_keep_chests)
    graph.add_edge(seadrift_row, seadrift_row_chests)

    if not graph.reverse_rando:
        graph.add_edge(START_NODE, rampart)
        graph.add_edge(rampart, town, RequirementEdge(battle=True))
        graph.add_edge(town, cave_mouth)
        graph.add_edge(cave_mouth, isla_de_muerta_popup, RequirementEdge(battle=True))
        graph.add_edge(isla_de_muerta_popup, boat_fight, RequirementEdge(battle=True))
        graph.add_edge(boat_fight, barrels_minigame)
        graph.add_edge(barrels_minigame, powder_store)
        graph.add_edge(powder_store, moonlight_nook)
        graph.add_edge(moonlight_nook, barbossa, RequirementEdge(battle=True))
        graph.add_edge(barbossa, grim_reaper_1, RequirementEdge(battle=True))
        graph.add_edge(grim_reaper_1, interceptors_hold)
        graph.add_edge(interceptors_hold, seadrift_row)
        graph.add_edge(seadrift_row, seadrift_keep)
        graph.add_edge(seadrift_keep, cursed_medallion_popup, RequirementEdge(battle=True))
        graph.add_edge(cursed_medallion_popup, grim_reaper_2, RequirementEdge(battle=True))
        graph.add_edge(grim_reaper_2, data_luxord, RequirementEdge(battle=True))
        graph.register_first_boss(barbossa)
        graph.register_last_story_boss(grim_reaper_2)

        # Puzzle pieces (regular graph only for now)
        powder_store_heart_piece_5 = graph.add_location(NodeId.PowderStoreHeartPiece5, [
            puzzle_piece(32, CheckLocation.PowderStoreHeartPiece5, pr, pieces.HeartPiece),
        ])
        rampart_heart_piece_7 = graph.add_location(NodeId.RampartHeartPiece7, [
            puzzle_piece(24, CheckLocation.RampartHeartPiece7, pr, pieces.HeartPiece),
        ])
        powder_store_duality_piece_4 = graph.add_location(NodeId.PowderStoreDualityPiece4, [
            puzzle_piece(33, CheckLocation.PowderStoreDualityPiece4, pr, pieces.DualityPiece),
        ])
        town_duality_piece_11 = graph.add_location(NodeId.TownDualityPiece11, [
            puzzle_piece(26, CheckLocation.TownDualityPiece11, pr, pieces.DualityPiece),
        ])
        town_frontier_piece_7 = graph.add_location(NodeId.TownFrontierPiece7, [
            puzzle_piece(27, CheckLocation.TownFrontierPiece7, pr, pieces.FrontierPiece),
        ])
        seadrift_keep_daylight_piece_33 = graph.add_location(NodeId.SeadriftKeepDaylightPiece33, [
            puzzle_piece(35, CheckLocation.SeadriftKeepDaylightPiece33, pr, pieces.DaylightPiece),
        ])
        captains_stateroom_daylight_piece_36 = graph.add_location(NodeId.CaptainsStateroomDaylightPiece36, [
            puzzle_piece(30, CheckLocation.CaptainsStateroomDaylightPiece36, pr, pieces.DaylightPiece),
        ])
        black_pearl_daylight_piece_39 = graph.add_location(NodeId.BlackPearlDaylightPiece39, [
            puzzle_piece(29, CheckLocation.BlackPearlDaylightPiece39, pr, pieces.DaylightPiece),
        ])
        black_pearl_daylight_piece_45 = graph.add_location(NodeId.BlackPearlDaylightPiece45, [
            puzzle_piece(28, CheckLocation.BlackPearlDaylightPiece45, pr, pieces.DaylightPiece),
        ])
        interceptors_hold_sunset_piece_5 = graph.add_location(NodeId.InterceptorsHoldSunsetPiece5, [
            puzzle_piece(31, CheckLocation.InterceptorsHoldSunsetPiece5, pr, pieces.SunsetPiece),
        ])
        seadrift_keep_sunset_piece_33 = graph.add_location(NodeId.SeadriftKeepSunsetPiece33, [
            puzzle_piece(34, CheckLocation.SeadriftKeepSunsetPiece33, pr, pieces.SunsetPiece),
        ])
        seadrift_row_sunset_piece_39 = graph.add_location(NodeId.SeadriftRowSunsetPiece39, [
            puzzle_piece(36, CheckLocation.SeadriftRowSunsetPiece39, pr, pieces.SunsetPiece),
        ])
        harbor_sunset_piece_42 = graph.add_location(NodeId.HarborSunsetPiece42, [
            puzzle_piece(25, CheckLocation.HarborSunsetPiece42, pr, pieces.SunsetPiece),
        ])
        graph.add_edge(powder_store, powder_store_heart_piece_5)
        graph.add_edge(rampart, rampart_heart_piece_7)
        graph.add_edge(powder_store, powder_store_duality_piece_4)
        graph.add_edge(town, town_duality_piece_11)
        graph.add_edge(town, town_frontier_piece_7)
        graph.add_edge(seadrift_keep, seadrift_keep_daylight_piece_33)
        graph.add_edge(barbossa, captains_stateroom_daylight_piece_36)
        graph.add_edge(barbossa, black_pearl_daylight_piece_39)
        graph.add_edge(barbossa, black_pearl_daylight_piece_45)
        graph.add_edge(interceptors_hold, interceptors_hold_sunset_piece_5)
        graph.add_edge(seadrift_keep, seadrift_keep_sunset_piece_33)
        graph.add_edge(seadrift_row, seadrift_row_sunset_piece_39)
        graph.add_edge(town, harbor_sunset_piece_42)
    else:
        graph.add_edge(START_NODE, rampart)
        graph.add_edge(rampart, grim_reaper_1, RequirementEdge(battle=True))
        graph.add_edge(grim_reaper_1, interceptors_hold)
        graph.add_edge(interceptors_hold, seadrift_row)
        graph.add_edge(seadrift_row, seadrift_keep)
        graph.add_edge(seadrift_keep, cursed_medallion_popup, RequirementEdge(battle=True))
        graph.add_edge(cursed_medallion_popup, cave_mouth)
        graph.add_edge(cave_mouth, grim_reaper_2, RequirementEdge(battle=True))
        graph.add_edge(grim_reaper_2, town, RequirementEdge(battle=True))
        graph.add_edge(town, isla_de_muerta_popup, RequirementEdge(battle=True))
        graph.add_edge(isla_de_muerta_popup, boat_fight, RequirementEdge(battle=True))
        graph.add_edge(boat_fight, barrels_minigame)
        graph.add_edge(barrels_minigame, powder_store)
        graph.add_edge(powder_store, moonlight_nook)
        graph.add_edge(moonlight_nook, barbossa, RequirementEdge(battle=True))
        graph.add_edge(barbossa, data_luxord, RequirementEdge(battle=True))
        graph.register_first_boss(grim_reaper_2)
        graph.register_last_story_boss(barbossa)

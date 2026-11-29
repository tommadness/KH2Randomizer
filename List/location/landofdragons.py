from enum import StrEnum

from List.configDict import locationType
from List.inventory import misc, magic, keyblade, ability, pieces
from List.location.graph import DefaultLogicGraph, RequirementEdge, chest, popup, item_bonus, hybrid_bonus, \
    LocationGraphBuilder, START_NODE, puzzle_piece
from Module.itemPlacementRestriction import ItemPlacementHelpers


class NodeId(StrEnum):
    BambooGrove = "Bamboo Grove"
    BambooGroveChests = "Bamboo Grove Chests"
    EncampmentAreaMap = "Encampment Area Map"
    Mission3 = "Mission 3"
    Checkpoint = "Checkpoint"
    CheckpointChests = "Checkpoint Chests"
    MountainTrail = "Mountain Trail"
    MountainTrailChests = "Mountain Trail Chests"
    VillageCaveMapPopup = "Village Cave Map Popup"
    VillageCave = "Village Cave"
    VillageCaveChests = "Village Cave Chests"
    VillageCaveBonus = "Village Cave Bonus"
    Ridge = "Ridge"
    RidgeChests = "Ridge Chests"
    ShanYu = "Shan-Yu"
    ThroneRoom = "Throne Room"
    ThroneRoomChests = "Throne Room Chests"
    StormRider = "Storm Rider"
    DataXigbar = "Data Xigbar"
    RidgeAwakeningPiece8 = "Ridge Puzzle Piece (Awakening #8)"
    RidgeAwakeningPiece11 = "Ridge Puzzle Piece (Awakening #11)"
    VillageAwakeningPiece12 = "Village Puzzle Piece (Awakening #12)"
    EncampmentHeartPiece10 = "Encampment Puzzle Piece (Heart #10)"
    VillageHeartPiece11 = "Village Puzzle Piece (Heart #11)"
    MountainTrailFrontierPiece8 = "Mountain Trail Puzzle Piece (Frontier #8)"
    VillageDaylightPiece8 = "Village Puzzle Piece (Daylight #8)"
    ThroneRoomDaylightPiece9 = "Throne Room Puzzle Piece (Daylight #9)"
    ThroneRoomDaylightPiece15 = "Throne Room Puzzle Piece (Daylight #15)"
    EncampmentSunsetPiece43 = "Encampment Puzzle Piece (Sunset #43)"


class CheckLocation(StrEnum):
    BambooGroveDarkShard = "Bamboo Grove Dark Shard"
    BambooGroveEther = "Bamboo Grove Ether"
    BambooGroveMythrilShard = "Bamboo Grove Mythril Shard"
    EncampmentAreaMap = "Encampment Area Map"
    Mission3 = "Mission 3"
    CheckpointHiPotion = "Checkpoint Hi-Potion"
    CheckpointMythrilShard = "Checkpoint Mythril Shard"
    MountainTrailLightningShard = "Mountain Trail Lightning Shard"
    MountainTrailRecoveryRecipe = "Mountain Trail Recovery Recipe"
    MountainTrailEther = "Mountain Trail Ether"
    MountainTrailMythrilShard = "Mountain Trail Mythril Shard"
    VillageCaveAreaMap = "Village Cave Area Map"
    VillageCaveApBoost = "Village Cave AP Boost"
    VillageCaveDarkShard = "Village Cave Dark Shard"
    VillageCaveBonus = "Village Cave Bonus"
    RidgeFrostShard = "Ridge Frost Shard"
    RidgeApBoost = "Ridge AP Boost"
    ShanYuBonus = "Shan-Yu"
    HiddenDragon = "Hidden Dragon"
    ThroneRoomTornPages = "Throne Room Torn Pages"
    ThroneRoomPalaceMap = "Throne Room Palace Map"
    ThroneRoomApBoost = "Throne Room AP Boost"
    ThroneRoomQueenRecipe = "Throne Room Queen Recipe"
    ThroneRoomApBoost2 = "Throne Room AP Boost (2)"
    ThroneRoomOgreShield = "Throne Room Ogre Shield"
    ThroneRoomMythrilCrystal = "Throne Room Mythril Crystal"
    ThroneRoomOrichalcum = "Throne Room Orichalcum"
    StormRiderBonus = "Storm Rider"
    DataXigbarDefenseBoost = "Xigbar (Data) Defense Boost"
    RidgeAwakeningPiece8 = "Ridge Puzzle Piece (Awakening #8)"
    RidgeAwakeningPiece11 = "Ridge Puzzle Piece (Awakening #11)"
    VillageAwakeningPiece12 = "Village Puzzle Piece (Awakening #12)"
    EncampmentHeartPiece10 = "Encampment Puzzle Piece (Heart #10)"
    VillageHeartPiece11 = "Village Puzzle Piece (Heart #11)"
    MountainTrailFrontierPiece8 = "Mountain Trail Puzzle Piece (Frontier #8)"
    VillageDaylightPiece8 = "Village Puzzle Piece (Daylight #8)"
    ThroneRoomDaylightPiece9 = "Throne Room Puzzle Piece (Daylight #9)"
    ThroneRoomDaylightPiece15 = "Throne Room Puzzle Piece (Daylight #15)"
    EncampmentSunsetPiece43 = "Encampment Puzzle Piece (Sunset #43)"

class LoDLogicGraph(DefaultLogicGraph):
    def __init__(self,reverse_rando,keyblade_unlocks):
        DefaultLogicGraph.__init__(self,NodeId)
        keyblade_lambda = lambda inv : not keyblade_unlocks or ItemPlacementHelpers.need_lod_keyblade(inv)
        self.logic[NodeId.BambooGrove][NodeId.BambooGroveChests] = keyblade_lambda
        self.logic[NodeId.Checkpoint][NodeId.CheckpointChests] = keyblade_lambda
        self.logic[NodeId.MountainTrail][NodeId.MountainTrailChests] = keyblade_lambda
        self.logic[NodeId.VillageCave][NodeId.VillageCaveChests] = keyblade_lambda
        self.logic[NodeId.Ridge][NodeId.RidgeChests] = keyblade_lambda
        self.logic[NodeId.ThroneRoom][NodeId.ThroneRoomChests] = keyblade_lambda
        if not reverse_rando:
            self.logic[START_NODE][NodeId.BambooGrove] = ItemPlacementHelpers.lod1_check
            self.logic[NodeId.ShanYu][NodeId.ThroneRoom] = ItemPlacementHelpers.lod2_check

            self.logic[NodeId.EncampmentAreaMap][NodeId.EncampmentHeartPiece10] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=1)
            self.logic[NodeId.VillageCaveMapPopup][NodeId.VillageHeartPiece11] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=1)
            self.logic[NodeId.MountainTrail][NodeId.MountainTrailFrontierPiece8] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=2, aerial_dodge=1)
            self.logic[NodeId.VillageCaveMapPopup][NodeId.VillageDaylightPiece8] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=2, aerial_dodge=2)
            self.logic[NodeId.ThroneRoom][NodeId.ThroneRoomDaylightPiece9] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=2, aerial_dodge=1)
            self.logic[NodeId.ThroneRoom][NodeId.ThroneRoomDaylightPiece15] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=3, aerial_dodge=1, glide=3)
            self.logic[NodeId.EncampmentAreaMap][NodeId.EncampmentSunsetPiece43] = \
                ItemPlacementHelpers.need_growth_levels(aerial_dodge=1, glide=2)
        else:
            self.logic[START_NODE][NodeId.MountainTrail] = ItemPlacementHelpers.lod1_check
            self.logic[NodeId.StormRider][NodeId.BambooGrove] = ItemPlacementHelpers.lod2_check

def make_graph(graph: LocationGraphBuilder):
    lod = locationType.LoD
    keyblades_unlock_chests = graph.is_world_keyblade_locked(lod)
    lod_logic = LoDLogicGraph(graph.reverse_rando,keyblades_unlock_chests)
    graph.add_logic(lod_logic)

    bamboo_grove_chests = graph.add_location(NodeId.BambooGroveChests, [
        chest(245, CheckLocation.BambooGroveDarkShard, lod),
        chest(497, CheckLocation.BambooGroveEther, lod),
        chest(498, CheckLocation.BambooGroveMythrilShard, lod),
    ])
    bamboo_grove = graph.add_location(NodeId.BambooGrove, [])
    encampment_area_map = graph.add_location(NodeId.EncampmentAreaMap, [
        popup(350, CheckLocation.EncampmentAreaMap, lod),
    ])
    mission3 = graph.add_location(NodeId.Mission3, [
        popup(417, CheckLocation.Mission3, lod),
    ])
    checkpoint_chests = graph.add_location(NodeId.CheckpointChests, [
        chest(21, CheckLocation.CheckpointHiPotion, lod),
        chest(121, CheckLocation.CheckpointMythrilShard, lod),
    ])
    checkpoint = graph.add_location(NodeId.Checkpoint, [])
    mountain_trail_chests = graph.add_location(NodeId.MountainTrailChests, [
        chest(22, CheckLocation.MountainTrailLightningShard, lod),
        chest(23, CheckLocation.MountainTrailRecoveryRecipe, lod),
        chest(122, CheckLocation.MountainTrailEther, lod),
        chest(123, CheckLocation.MountainTrailMythrilShard, lod),
    ])
    mountain_trail = graph.add_location(NodeId.MountainTrail, [])
    village_cave_map_popup = graph.add_location(NodeId.VillageCaveMapPopup, [
        popup(495, CheckLocation.VillageCaveAreaMap, lod),
    ])
    village_cave_chests = graph.add_location(NodeId.VillageCaveChests, [
        chest(124, CheckLocation.VillageCaveApBoost, lod),
        chest(125, CheckLocation.VillageCaveDarkShard, lod),
    ])
    village_cave = graph.add_location(NodeId.VillageCave, [])
    village_cave_bonus = graph.add_location(NodeId.VillageCaveBonus, [
        item_bonus(43, CheckLocation.VillageCaveBonus, lod, vanilla=ability.SlideDash),
    ])
    ridge_chests = graph.add_location(NodeId.RidgeChests, [
        chest(24, CheckLocation.RidgeFrostShard, lod),
        chest(126, CheckLocation.RidgeApBoost, lod),
    ])
    ridge = graph.add_location(NodeId.Ridge, [])
    shan_yu = graph.add_location(NodeId.ShanYu, [
        hybrid_bonus(9, CheckLocation.ShanYuBonus, lod, vanilla=ability.AerialSweep),
        popup(257, CheckLocation.HiddenDragon, lod, vanilla=keyblade.HiddenDragon),
    ])
    throne_room_chests = graph.add_location(NodeId.ThroneRoomChests, [
        chest(25, CheckLocation.ThroneRoomTornPages, lod, vanilla=misc.TornPages),
        chest(127, CheckLocation.ThroneRoomPalaceMap, lod),
        chest(26, CheckLocation.ThroneRoomApBoost, lod),
        chest(27, CheckLocation.ThroneRoomQueenRecipe, lod),
        chest(128, CheckLocation.ThroneRoomApBoost2, lod),
        chest(129, CheckLocation.ThroneRoomOgreShield, lod),
        chest(130, CheckLocation.ThroneRoomMythrilCrystal, lod),
        chest(131, CheckLocation.ThroneRoomOrichalcum, lod),
    ])
    throne_room = graph.add_location(NodeId.ThroneRoom, [])
    storm_rider = graph.add_location(NodeId.StormRider, [
        item_bonus(10, CheckLocation.StormRiderBonus, lod, vanilla=magic.Thunder),
    ])
    data_xigbar = graph.add_location(NodeId.DataXigbar, [
        popup(555, CheckLocation.DataXigbarDefenseBoost, [lod, locationType.DataOrg]),
    ])

    graph.register_superboss(data_xigbar)
    
    graph.add_edge(bamboo_grove, bamboo_grove_chests)
    graph.add_edge(checkpoint, checkpoint_chests)
    graph.add_edge(mountain_trail, mountain_trail_chests)
    graph.add_edge(village_cave, village_cave_chests)
    graph.add_edge(ridge, ridge_chests)
    graph.add_edge(throne_room, throne_room_chests)

    if not graph.reverse_rando:
        graph.add_edge(START_NODE, bamboo_grove)
        graph.add_edge(bamboo_grove, encampment_area_map)
        graph.add_edge(encampment_area_map, mission3, RequirementEdge(battle=True))
        graph.add_edge(encampment_area_map, checkpoint)
        graph.add_edge(mission3, mountain_trail, RequirementEdge(battle=True))
        graph.add_edge(mountain_trail, village_cave_map_popup, RequirementEdge(battle=True))
        graph.add_edge(village_cave_map_popup, village_cave)
        graph.add_edge(village_cave, village_cave_bonus, RequirementEdge(battle=True))
        graph.add_edge(village_cave_bonus, ridge)
        graph.add_edge(ridge, shan_yu, RequirementEdge(battle=True))
        graph.add_edge(shan_yu, throne_room, RequirementEdge(battle=True, req=ItemPlacementHelpers.lod2_check))
        graph.add_edge(throne_room, storm_rider, RequirementEdge(battle=True))
        graph.add_edge(storm_rider, data_xigbar, RequirementEdge(battle=True))
        graph.register_first_boss(shan_yu)
        graph.register_last_story_boss(storm_rider)

        # Puzzle pieces (regular graph only for now)
        ridge_awakening_piece_8 = graph.add_location(NodeId.RidgeAwakeningPiece8, [
            puzzle_piece(108, CheckLocation.RidgeAwakeningPiece8, lod, pieces.AwakeningPiece),
        ])
        ridge_awakening_piece_11 = graph.add_location(NodeId.RidgeAwakeningPiece11, [
            puzzle_piece(109, CheckLocation.RidgeAwakeningPiece11, lod, pieces.AwakeningPiece),
        ])
        village_awakening_piece_12 = graph.add_location(NodeId.VillageAwakeningPiece12, [
            puzzle_piece(106, CheckLocation.VillageAwakeningPiece12, lod, pieces.AwakeningPiece),
        ])
        encampment_heart_piece_10 = graph.add_location(NodeId.EncampmentHeartPiece10, [
            puzzle_piece(102, CheckLocation.EncampmentHeartPiece10, lod, pieces.HeartPiece),
        ])
        village_heart_piece_11 = graph.add_location(NodeId.VillageHeartPiece11, [
            puzzle_piece(105, CheckLocation.VillageHeartPiece11, lod, pieces.HeartPiece),
        ])
        mountain_trail_frontier_piece_8 = graph.add_location(NodeId.MountainTrailFrontierPiece8, [
            puzzle_piece(104, CheckLocation.MountainTrailFrontierPiece8, lod, pieces.FrontierPiece),
        ])
        village_daylight_piece_8 = graph.add_location(NodeId.VillageDaylightPiece8, [
            puzzle_piece(107, CheckLocation.VillageDaylightPiece8, lod, pieces.DaylightPiece),
        ])
        throne_room_daylight_piece_9 = graph.add_location(NodeId.ThroneRoomDaylightPiece9, [
            puzzle_piece(110, CheckLocation.ThroneRoomDaylightPiece9, lod, pieces.DaylightPiece),
        ])
        throne_room_daylight_piece_15 = graph.add_location(NodeId.ThroneRoomDaylightPiece15, [
            puzzle_piece(111, CheckLocation.ThroneRoomDaylightPiece15, lod, pieces.DaylightPiece),
        ])
        encampment_sunset_piece_43 = graph.add_location(NodeId.EncampmentSunsetPiece43, [
            puzzle_piece(103, CheckLocation.EncampmentSunsetPiece43, lod, pieces.SunsetPiece),
        ])
        graph.add_edge(ridge, ridge_awakening_piece_8)
        graph.add_edge(ridge, ridge_awakening_piece_11)
        graph.add_edge(village_cave_map_popup, village_awakening_piece_12)
        graph.add_edge(encampment_area_map, encampment_heart_piece_10)
        graph.add_edge(village_cave_map_popup, village_heart_piece_11)
        graph.add_edge(mountain_trail, mountain_trail_frontier_piece_8)
        graph.add_edge(village_cave_map_popup, village_daylight_piece_8)
        graph.add_edge(throne_room, throne_room_daylight_piece_9)
        graph.add_edge(throne_room, throne_room_daylight_piece_15)
        graph.add_edge(encampment_area_map, encampment_sunset_piece_43)
    else:
        graph.add_edge(START_NODE, mountain_trail)
        graph.add_edge(mountain_trail, checkpoint)
        graph.add_edge(mountain_trail, ridge)
        graph.add_edge(ridge, throne_room, RequirementEdge(battle=True))
        graph.add_edge(throne_room, storm_rider, RequirementEdge(battle=True))
        graph.add_edge(storm_rider, bamboo_grove, RequirementEdge(req=ItemPlacementHelpers.lod2_check))
        graph.add_edge(bamboo_grove, encampment_area_map, RequirementEdge(battle=True))
        graph.add_edge(encampment_area_map, mission3)
        graph.add_edge(mission3, village_cave_map_popup, RequirementEdge(battle=True))
        graph.add_edge(village_cave_map_popup, village_cave)
        graph.add_edge(village_cave, village_cave_bonus, RequirementEdge(battle=True))
        graph.add_edge(village_cave_bonus, shan_yu, RequirementEdge(battle=True))
        graph.add_edge(shan_yu, data_xigbar, RequirementEdge(battle=True))
        graph.register_first_boss(storm_rider)
        graph.register_last_story_boss(shan_yu)

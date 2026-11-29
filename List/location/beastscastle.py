from enum import StrEnum

from List.configDict import locationType
from List.inventory import magic, keyblade, ability, report, pieces
from List.location.graph import DefaultLogicGraph, RequirementEdge, chest, popup, item_bonus, stat_bonus, hybrid_bonus, \
    LocationGraphBuilder, START_NODE, puzzle_piece
from Module.itemPlacementRestriction import ItemPlacementHelpers


class NodeId(StrEnum):
    BeastsCastleCourtyard = "BC Courtyard"
    BeastsCastleCourtyardChests = "BC Courtyard Chests"
    BellesRoom = "Belle's Room"
    BellesRoomChests = "Belle's Room Chests"
    EastWing = "East Wing"
    EastWingChests = "East Wing Chests"
    WestHall = "West Hall"
    WestHallChests = "West Hall Chests"
    Thresholder = "Thresholder"
    Dungeon = "Dungeon"
    DungeonChests = "Dungeon Chests"
    SecretPassage = "Secret Passage"
    SecretPassageChests = "Secret Passage Chests"
    WestHallPostDungeon = "West Hall Post Dungeon"
    WestHallPostDungeonChests = "West Hall Post Dungeon Chests"
    WestWing = "West Wing"
    WestWingChests = "West Wing Chests"
    BeastBonus = "Beast Bonus"
    BeastsRoom = "Beast's Room"
    BeastsRoomChests = "Beast's Room Chests"
    DarkThorn = "Dark Thorn"
    RumblingRose = "Rumbling Rose"
    Xaldin = "Xaldin"
    DataXaldin = "Data Xaldin"
    UndercroftAwakeningPiece4 = "Undercroft Puzzle Piece (Awakening #4)"
    BeastsRoomAwakeningPiece6 = "The Beast's Room Puzzle Piece (Awakening #6)"
    SecretPassageAwakeningPiece7 = "Secret Passage Puzzle Piece (Awakening #7)"
    SecretPassageAwakeningPiece9 = "Secret Passage Puzzle Piece (Awakening #9)"
    UndercroftAwakeningPiece10 = "Undercroft Puzzle Piece (Awakening #10)"
    WestWingHeartPiece12 = "The West Wing Puzzle Piece (Heart #12)"
    WestHallDaylightPiece43 = "The West Hall Puzzle Piece (Daylight #43)"
    BridgeSunsetPiece28 = "Bridge Puzzle Piece (Sunset #28)"
    EntranceHallSunsetPiece37 = "Entrance Hall Puzzle Piece (Sunset #37)"


class CheckLocation(StrEnum):
    CourtyardApBoost = "BC Courtyard AP Boost"
    CourtyardHiPotion = "BC Courtyard Hi-Potion"
    CourtyardMythrilShard = "BC Courtyard Mythril Shard"
    BellesRoomCastleMap = "Belle's Room Castle Map"
    BellesRoomMegaRecipe = "Belle's Room Mega-Recipe"
    EastWingMythrilShard = "The East Wing Mythril Shard"
    EastWingTent = "The East Wing Tent"
    WestHallHiPotion = "The West Hall Hi-Potion"
    WestHallPowerShard = "The West Hall Power Shard"
    WestHallMythrilShard2 = "The West Hall Mythril Shard (2)"
    WestHallBrightStone = "The West Hall Bright Stone"
    WestHallMythrilShard = "The West Hall Mythril Shard"
    Thresholder = "Thresholder"
    DungeonBasementMap = "Dungeon Basement Map"
    DungeonApBoost = "Dungeon AP Boost"
    SecretPassageMythrilShard = "Secret Passage Mythril Shard"
    SecretPassageHiPotion = "Secret Passage Hi-Potion"
    SecretPassageLucidShard = "Secret Passage Lucid Shard"
    WestHallPostDungeonApBoost = "The West Hall AP Boost (Post Dungeon)"
    WestWingMythrilShard = "The West Wing Mythril Shard"
    WestWingTent = "The West Wing Tent"
    Beast = "Beast"
    BeastsRoomBlazingShard = "The Beast's Room Blazing Shard"
    DarkThorn = "Dark Thorn Bonus"
    DarkThornCureElement = "Dark Thorn Cure Element"
    RumblingRose = "Rumbling Rose"
    CastleWallsMap = "Castle Walls Map"
    XaldinBonus = "Xaldin Bonus"
    XaldinSecretAnsemReport4 = "Secret Ansem Report 4"
    DataXaldin = "Xaldin (Data) Defense Boost"
    UndercroftAwakeningPiece4 = "Undercroft Puzzle Piece (Awakening #4)"
    BeastsRoomAwakeningPiece6 = "The Beast's Room Puzzle Piece (Awakening #6)"
    SecretPassageAwakeningPiece7 = "Secret Passage Puzzle Piece (Awakening #7)"
    SecretPassageAwakeningPiece9 = "Secret Passage Puzzle Piece (Awakening #9)"
    UndercroftAwakeningPiece10 = "Undercroft Puzzle Piece (Awakening #10)"
    WestWingHeartPiece12 = "The West Wing Puzzle Piece (Heart #12)"
    WestHallDaylightPiece43 = "The West Hall Puzzle Piece (Daylight #43)"
    BridgeSunsetPiece28 = "Bridge Puzzle Piece (Sunset #28)"
    EntranceHallSunsetPiece37 = "Entrance Hall Puzzle Piece (Sunset #37)"

class BCLogicGraph(DefaultLogicGraph):
    def __init__(self,reverse_rando,keyblade_unlocks):
        DefaultLogicGraph.__init__(self,NodeId)
        keyblade_lambda = lambda inv : not keyblade_unlocks or ItemPlacementHelpers.need_bc_keyblade(inv)
        self.logic[NodeId.BeastsCastleCourtyard][NodeId.BeastsCastleCourtyardChests] = keyblade_lambda
        self.logic[NodeId.BellesRoom][NodeId.BellesRoomChests] = keyblade_lambda
        self.logic[NodeId.EastWing][NodeId.EastWingChests] = keyblade_lambda
        self.logic[NodeId.WestHall][NodeId.WestHallChests] = keyblade_lambda
        self.logic[NodeId.Dungeon][NodeId.DungeonChests] = keyblade_lambda
        self.logic[NodeId.SecretPassage][NodeId.SecretPassageChests] = keyblade_lambda
        self.logic[NodeId.WestHallPostDungeon][NodeId.WestHallPostDungeonChests] = keyblade_lambda
        self.logic[NodeId.WestWing][NodeId.WestWingChests] = keyblade_lambda
        self.logic[NodeId.BeastsRoom][NodeId.BeastsRoomChests] = keyblade_lambda
        if not reverse_rando:
            self.logic[START_NODE][NodeId.BeastsCastleCourtyard] = ItemPlacementHelpers.bc1_check
            self.logic[NodeId.DarkThorn][NodeId.RumblingRose] = ItemPlacementHelpers.bc2_check

            self.logic[NodeId.WestHall][NodeId.WestHallDaylightPiece43] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=2, aerial_dodge=1)
            self.logic[NodeId.BeastsCastleCourtyard][NodeId.EntranceHallSunsetPiece37] = \
                ItemPlacementHelpers.need_growth_levels(aerial_dodge=1, glide=2)
        else:
            self.logic[START_NODE][NodeId.WestHall] = ItemPlacementHelpers.bc1_check
            self.logic[NodeId.Xaldin][NodeId.BeastsCastleCourtyard] = ItemPlacementHelpers.bc2_check

def make_graph(graph: LocationGraphBuilder):
    bc = locationType.BC
    keyblades_unlock_chests = graph.is_world_keyblade_locked(bc)
    bc_logic = BCLogicGraph(graph.reverse_rando,keyblades_unlock_chests)
    graph.add_logic(bc_logic)

    courtyard_chests = graph.add_location(NodeId.BeastsCastleCourtyardChests, [
        chest(39, CheckLocation.CourtyardApBoost, bc),
        chest(40, CheckLocation.CourtyardHiPotion, bc),
        chest(505, CheckLocation.CourtyardMythrilShard, bc),
    ])
    courtyard = graph.add_location(NodeId.BeastsCastleCourtyard, [])
    belles_room_chests = graph.add_location(NodeId.BellesRoomChests, [
        chest(46, CheckLocation.BellesRoomCastleMap, bc),
        chest(240, CheckLocation.BellesRoomMegaRecipe, bc),
    ])
    belles_room = graph.add_location(NodeId.BellesRoom, [])
    east_wing_chests = graph.add_location(NodeId.EastWingChests, [
        chest(63, CheckLocation.EastWingMythrilShard, bc),
        chest(155, CheckLocation.EastWingTent, bc),
    ])
    east_wing = graph.add_location(NodeId.EastWing, [])
    west_hall_chests = graph.add_location(NodeId.WestHallChests, [
        chest(41, CheckLocation.WestHallHiPotion, bc),
        chest(207, CheckLocation.WestHallPowerShard, bc),
        chest(208, CheckLocation.WestHallMythrilShard2, bc),
        chest(159, CheckLocation.WestHallBrightStone, bc),
        chest(206, CheckLocation.WestHallMythrilShard, bc),
    ])
    west_hall = graph.add_location(NodeId.WestHall, [])
    thresholder = graph.add_location(NodeId.Thresholder, [
        item_bonus(2, CheckLocation.Thresholder, bc, vanilla=ability.UpperSlash),
    ])
    dungeon_chests = graph.add_location(NodeId.DungeonChests, [
        chest(239, CheckLocation.DungeonBasementMap, bc),
        chest(43, CheckLocation.DungeonApBoost, bc),
    ])
    dungeon = graph.add_location(NodeId.Dungeon, [])
    secret_passage_chests = graph.add_location(NodeId.SecretPassageChests, [
        chest(44, CheckLocation.SecretPassageMythrilShard, bc),
        chest(168, CheckLocation.SecretPassageHiPotion, bc),
        chest(45, CheckLocation.SecretPassageLucidShard, bc),
    ])
    secret_passage = graph.add_location(NodeId.SecretPassage, [])
    west_hall_post_dungeon_chests = graph.add_location(NodeId.WestHallPostDungeonChests, [
        chest(158, CheckLocation.WestHallPostDungeonApBoost, bc),
    ])
    west_hall_post_dungeon = graph.add_location(NodeId.WestHallPostDungeon, [])
    west_wing_chests = graph.add_location(NodeId.WestWingChests, [
        chest(42, CheckLocation.WestWingMythrilShard, bc),
        chest(164, CheckLocation.WestWingTent, bc),
    ])
    west_wing = graph.add_location(NodeId.WestWing, [])
    beast_bonus = graph.add_location(NodeId.BeastBonus, [
        stat_bonus(12, CheckLocation.Beast, bc),
    ])
    beasts_room_chests = graph.add_location(NodeId.BeastsRoomChests, [
        chest(241, CheckLocation.BeastsRoomBlazingShard, bc),
    ])
    beasts_room = graph.add_location(NodeId.BeastsRoom, [])
    dark_thorn = graph.add_location(NodeId.DarkThorn, [
        hybrid_bonus(3, CheckLocation.DarkThorn, bc, vanilla=ability.RetaliatingSlash),
        popup(299, CheckLocation.DarkThornCureElement, bc, vanilla=magic.Cure),
    ])
    rumbling_rose = graph.add_location(NodeId.RumblingRose, [
        popup(270, CheckLocation.RumblingRose, bc, vanilla=keyblade.RumblingRose),
        popup(325, CheckLocation.CastleWallsMap, bc),
    ])
    xaldin = graph.add_location(NodeId.Xaldin, [
        hybrid_bonus(4, CheckLocation.XaldinBonus, bc, vanilla=magic.Reflect),
        popup(528, CheckLocation.XaldinSecretAnsemReport4, bc, vanilla=report.AnsemReport4),
    ])
    data_xaldin = graph.add_location(NodeId.DataXaldin, [
        popup(559, CheckLocation.DataXaldin, [bc, locationType.DataOrg]),
    ])

    graph.register_superboss(data_xaldin)
    
    graph.add_edge(courtyard, courtyard_chests)
    graph.add_edge(belles_room, belles_room_chests)
    graph.add_edge(east_wing, east_wing_chests)
    graph.add_edge(west_hall, west_hall_chests)
    graph.add_edge(dungeon, dungeon_chests)
    graph.add_edge(secret_passage, secret_passage_chests)
    graph.add_edge(west_hall_post_dungeon, west_hall_post_dungeon_chests)
    graph.add_edge(west_wing, west_wing_chests)
    graph.add_edge(beasts_room, beasts_room_chests)

    if not graph.reverse_rando:
        graph.add_edge(START_NODE, courtyard)
        graph.add_edge(courtyard, belles_room)
        graph.add_edge(belles_room, east_wing)
        graph.add_edge(courtyard, west_hall)
        graph.add_edge(west_hall, thresholder, RequirementEdge(battle=True))
        graph.add_edge(thresholder, dungeon)
        graph.add_edge(dungeon, secret_passage)
        graph.add_edge(secret_passage, west_hall_post_dungeon)
        graph.add_edge(west_hall_post_dungeon, west_wing)
        graph.add_edge(west_wing, beast_bonus, RequirementEdge(battle=True))
        graph.add_edge(beast_bonus, beasts_room)
        graph.add_edge(beasts_room, dark_thorn, RequirementEdge(battle=True))
        graph.add_edge(dark_thorn, rumbling_rose, RequirementEdge(battle=True))
        graph.add_edge(rumbling_rose, xaldin, RequirementEdge(battle=True))
        graph.add_edge(xaldin, data_xaldin, RequirementEdge(battle=True))
        graph.register_first_boss(dark_thorn)
        graph.register_last_story_boss(xaldin)

        # Puzzle pieces (regular graph only for now)
        undercroft_awakening_piece_4 = graph.add_location(NodeId.UndercroftAwakeningPiece4, [
            puzzle_piece(18, CheckLocation.UndercroftAwakeningPiece4, bc, pieces.AwakeningPiece),
        ])
        beasts_room_awakening_piece_6 = graph.add_location(NodeId.BeastsRoomAwakeningPiece6, [
            puzzle_piece(15, CheckLocation.BeastsRoomAwakeningPiece6, bc, pieces.AwakeningPiece),
        ])
        secret_passage_awakening_piece_7 = graph.add_location(NodeId.SecretPassageAwakeningPiece7, [
            puzzle_piece(20, CheckLocation.SecretPassageAwakeningPiece7, bc, pieces.AwakeningPiece),
        ])
        secret_passage_awakening_piece_9 = graph.add_location(NodeId.SecretPassageAwakeningPiece9, [
            puzzle_piece(21, CheckLocation.SecretPassageAwakeningPiece9, bc, pieces.AwakeningPiece),
        ])
        undercroft_awakening_piece_10 = graph.add_location(NodeId.UndercroftAwakeningPiece10, [
            puzzle_piece(19, CheckLocation.UndercroftAwakeningPiece10, bc, pieces.AwakeningPiece),
        ])
        west_wing_heart_piece_12 = graph.add_location(NodeId.WestWingHeartPiece12, [
            puzzle_piece(17, CheckLocation.WestWingHeartPiece12, bc, pieces.HeartPiece),
        ])
        west_hall_daylight_piece_43 = graph.add_location(NodeId.WestHallDaylightPiece43, [
            puzzle_piece(16, CheckLocation.WestHallDaylightPiece43, bc, pieces.DaylightPiece),
        ])
        bridge_sunset_piece_28 = graph.add_location(NodeId.BridgeSunsetPiece28, [
            puzzle_piece(22, CheckLocation.BridgeSunsetPiece28, bc, pieces.SunsetPiece),
        ])
        entrance_hall_sunset_piece_37 = graph.add_location(NodeId.EntranceHallSunsetPiece37, [
            puzzle_piece(14, CheckLocation.EntranceHallSunsetPiece37, bc, pieces.SunsetPiece),
        ])
        graph.add_edge(dungeon, undercroft_awakening_piece_4)
        graph.add_edge(beasts_room, beasts_room_awakening_piece_6)
        graph.add_edge(secret_passage, secret_passage_awakening_piece_7)
        graph.add_edge(secret_passage, secret_passage_awakening_piece_9)
        graph.add_edge(dungeon, undercroft_awakening_piece_10)
        graph.add_edge(west_wing, west_wing_heart_piece_12)
        graph.add_edge(west_hall, west_hall_daylight_piece_43)
        graph.add_edge(rumbling_rose, bridge_sunset_piece_28)
        graph.add_edge(courtyard, entrance_hall_sunset_piece_37)
    else:
        graph.add_edge(START_NODE, west_hall, RequirementEdge(battle=True))
        graph.add_edge(west_hall, west_hall_post_dungeon)
        graph.add_edge(west_hall, west_wing)
        graph.add_edge(west_wing, beasts_room)
        graph.add_edge(beasts_room, rumbling_rose)
        graph.add_edge(rumbling_rose, xaldin, RequirementEdge(battle=True))
        graph.add_edge(xaldin, courtyard)
        graph.add_edge(courtyard, belles_room)
        graph.add_edge(belles_room, east_wing)
        graph.add_edge(east_wing, thresholder, RequirementEdge(battle=True))
        graph.add_edge(thresholder, dungeon)
        graph.add_edge(dungeon, secret_passage)
        graph.add_edge(secret_passage, beast_bonus, RequirementEdge(battle=True))
        graph.add_edge(beast_bonus, dark_thorn, RequirementEdge(battle=True))
        graph.add_edge(dark_thorn, data_xaldin, RequirementEdge(battle=True))
        graph.register_first_boss(xaldin)
        graph.register_last_story_boss(dark_thorn)

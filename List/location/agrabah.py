from enum import StrEnum

from List.configDict import locationType
from List.inventory import misc, magic, keyblade, ability, summon, pieces
from List.location.graph import RequirementEdge, chest, popup, item_bonus, stat_bonus, \
    LocationGraphBuilder, START_NODE, DefaultLogicGraph, puzzle_piece
from Module.itemPlacementRestriction import ItemPlacementHelpers


class NodeId(StrEnum):
    AgrabahMapPopup = "Agrabah Map Popup"
    Agrabah = "Agrabah"
    AgrabahChests = "Agrabah Chests"
    Bazaar = "Bazaar"
    BazaarChests = "Bazaar Chests"
    PalaceWalls = "Palace Walls"
    PalaceWallsChests = "Palace Walls Chests"
    CaveOfWondersEntrance = "Cave of Wonders Entrance"
    CaveOfWondersEntranceChests = "Cave of Wonders Entrance Chests"
    ValleyOfStone = "Valley of Stone"
    ValleyOfStoneChests = "Valley of Stone Chests"
    AbuEscort = "Abu Escort"
    ChasmOfChallenges = "Chasm of Challenges"
    ChasmOfChallengesChests = "Chasm of Challenges Chests"
    TreasureRoomBonus = "Treasure Room Bonus"
    TreasureRoom = "Treasure Room"
    TreasureRoomChests = "Treasure Room Chests"
    ElementalLords = "Elemental Lords"
    RuinedChamber = "Ruined Chamber"
    RuinedChamberChests = "Ruined Chamber Chests"
    GenieJafar = "Genie Jafar"
    Lexaeus = "AS Lexaeus"
    DataLexaeus = "Data Lexaeus"
    AgrabahDualityPiece5 = "Agrabah Puzzle Piece (Duality #5)"
    AgrabahFrontierPiece3 = "Agrabah Puzzle Piece (Frontier #3)"
    BazaarFrontierPiece9 = "Bazaar Puzzle Piece (Frontier #9)"
    ValleyOfStoneFrontierPiece10 = "The Cave of Wonders: Valley of Stone Puzzle Piece (Frontier #10)"
    TreasureRoomDaylightPiece6 = "The Cave of Wonders: Treasure Room Puzzle Piece (Daylight #6)"
    ChasmOfChallengesDaylightPiece10 = "The Cave of Wonders: Chasm of Challenges Puzzle Piece (Daylight #10)"
    ChasmOfChallengesDaylightPiece11 = "The Cave of Wonders: Chasm of Challenges Puzzle Piece (Daylight #11)"
    CaveEntranceDaylightPiece29 = "The Cave of Wonders: Entrance Puzzle Piece (Daylight #29)"
    SandsweptRuinsDaylightPiece35 = "Sandswept Ruins Puzzle Piece (Daylight #35)"
    ChasmOfChallengesDaylightPiece37 = "The Cave of Wonders: Chasm of Challenges Puzzle Piece (Daylight #37)"
    SandsweptRuinsDaylightPiece41 = "Sandswept Ruins Puzzle Piece (Daylight #41)"
    SandsweptRuinsSunsetPiece18 = "Sandswept Ruins Puzzle Piece (Sunset #18)"
    TreasureRoomSunsetPiece23 = "The Cave of Wonders: Treasure Room Puzzle Piece (Sunset #23)"
    BazaarSunsetPiece41 = "Bazaar Puzzle Piece (Sunset #41)"


class CheckLocation(StrEnum):
    AgrabahMap = "Agrabah Map"
    AgrabahDarkShard = "Agrabah Dark Shard"
    AgrabahMythrilShard = "Agrabah Mythril Shard"
    AgrabahHiPotion = "Agrabah Hi-Potion"
    AgrabahApBoost = "Agrabah AP Boost"
    AgrabahMythrilStone = "Agrabah Mythril Stone"
    AgrabahMythrilShard2 = "Agrabah Mythril Shard (2)"
    AgrabahSerenityShard = "Agrabah Serenity Shard"
    BazaarMythrilGem = "Bazaar Mythril Gem"
    BazaarPowerShard = "Bazaar Power Shard"
    BazaarHiPotion = "Bazaar Hi-Potion"
    BazaarApBoost = "Bazaar AP Boost"
    BazaarMythrilShard = "Bazaar Mythril Shard"
    PalaceWallsSkillRing = "Palace Walls Skill Ring"
    PalaceWallsMythrilStone = "Palace Walls Mythril Stone"
    CaveEntrancePowerStone = "Cave Entrance Power Stone"
    CaveEntranceMythrilShard = "Cave Entrance Mythril Shard"
    ValleyOfStoneMythrilStone = "Valley of Stone Mythril Stone"
    ValleyOfStoneApBoost = "Valley of Stone AP Boost"
    ValleyOfStoneMythrilShard = "Valley of Stone Mythril Shard"
    ValleyOfStoneHiPotion = "Valley of Stone Hi-Potion"
    AbuEscort = "Abu Escort"
    ChasmOfChallengesCaveOfWondersMap = "Chasm of Challenges Cave of Wonders Map"
    ChasmOfChallengesApBoost = "Chasm of Challenges AP Boost"
    TreasureRoomBonus = "Treasure Room"
    TreasureRoomApBoost = "Treasure Room AP Boost"
    TreasureRoomSerenityGem = "Treasure Room Serenity Gem"
    ElementalLordsBonus = "Elemental Lords"
    LampCharm = "Lamp Charm"
    RuinedChamberTornPages = "Ruined Chamber Torn Pages"
    RuinedChamberRuinsMap = "Ruined Chamber Ruins Map"
    GenieJafarBonus = "Genie Jafar"
    WishingLamp = "Wishing Lamp"
    LexaeusBonus = "Lexaeus Bonus"
    LexaeusStrengthBeyondStrength = "Lexaeus (AS) Strength Beyond Strength"
    DataLexaeus = "Lexaeus (Data) Lost Illusion"
    AgrabahDualityPiece5 = "Agrabah Puzzle Piece (Duality #5)"
    AgrabahFrontierPiece3 = "Agrabah Puzzle Piece (Frontier #3)"
    BazaarFrontierPiece9 = "Bazaar Puzzle Piece (Frontier #9)"
    ValleyOfStoneFrontierPiece10 = "The Cave of Wonders: Valley of Stone Puzzle Piece (Frontier #10)"
    TreasureRoomDaylightPiece6 = "The Cave of Wonders: Treasure Room Puzzle Piece (Daylight #6)"
    ChasmOfChallengesDaylightPiece10 = "The Cave of Wonders: Chasm of Challenges Puzzle Piece (Daylight #10)"
    ChasmOfChallengesDaylightPiece11 = "The Cave of Wonders: Chasm of Challenges Puzzle Piece (Daylight #11)"
    CaveEntranceDaylightPiece29 = "The Cave of Wonders: Entrance Puzzle Piece (Daylight #29)"
    SandsweptRuinsDaylightPiece35 = "Sandswept Ruins Puzzle Piece (Daylight #35)"
    ChasmOfChallengesDaylightPiece37 = "The Cave of Wonders: Chasm of Challenges Puzzle Piece (Daylight #37)"
    SandsweptRuinsDaylightPiece41 = "Sandswept Ruins Puzzle Piece (Daylight #41)"
    SandsweptRuinsSunsetPiece18 = "Sandswept Ruins Puzzle Piece (Sunset #18)"
    TreasureRoomSunsetPiece23 = "The Cave of Wonders: Treasure Room Puzzle Piece (Sunset #23)"
    BazaarSunsetPiece41 = "Bazaar Puzzle Piece (Sunset #41)"

class AGLogicGraph(DefaultLogicGraph):
    def __init__(self,reverse_rando,keyblade_unlocks):
        DefaultLogicGraph.__init__(self,NodeId)
        keyblade_lambda = lambda inv : not keyblade_unlocks or ItemPlacementHelpers.need_ag_keyblade(inv)
        self.logic[NodeId.Agrabah][NodeId.AgrabahChests] = keyblade_lambda
        self.logic[NodeId.Bazaar][NodeId.BazaarChests] = keyblade_lambda
        self.logic[NodeId.PalaceWalls][NodeId.PalaceWallsChests] = keyblade_lambda
        self.logic[NodeId.CaveOfWondersEntrance][NodeId.CaveOfWondersEntranceChests] = keyblade_lambda
        self.logic[NodeId.ValleyOfStone][NodeId.ValleyOfStoneChests] = keyblade_lambda
        self.logic[NodeId.ChasmOfChallenges][NodeId.ChasmOfChallengesChests] = keyblade_lambda
        self.logic[NodeId.TreasureRoom][NodeId.TreasureRoomChests] = keyblade_lambda
        self.logic[NodeId.RuinedChamber][NodeId.RuinedChamberChests] = keyblade_lambda
        if not reverse_rando:
            self.logic[START_NODE][NodeId.AgrabahMapPopup] = ItemPlacementHelpers.ag1_check
            self.logic[NodeId.ElementalLords][NodeId.RuinedChamber] = lambda inv : ItemPlacementHelpers.ag2_check(inv) and ItemPlacementHelpers.need_fire_blizzard_thunder(inv)

            self.logic[NodeId.TreasureRoom][NodeId.TreasureRoomSunsetPiece23] = \
                ItemPlacementHelpers.need_growth_levels(high_jump=3)
            self.logic[NodeId.Bazaar][NodeId.BazaarSunsetPiece41] = ItemPlacementHelpers.need_growth_levels(high_jump=2)
        else:
            self.logic[START_NODE][NodeId.Agrabah] = ItemPlacementHelpers.ag1_check
            self.logic[NodeId.PalaceWalls][NodeId.RuinedChamber] = ItemPlacementHelpers.need_fire_blizzard_thunder
            self.logic[NodeId.Lexaeus][NodeId.AgrabahMapPopup] = ItemPlacementHelpers.ag2_check


def make_graph(graph: LocationGraphBuilder):
    ag = locationType.Agrabah
    keyblades_unlock_chests = graph.is_world_keyblade_locked(ag)
    ag_logic = AGLogicGraph(graph.reverse_rando,keyblades_unlock_chests)
    graph.add_logic(ag_logic)

    agrabah_map_popup = graph.add_location(NodeId.AgrabahMapPopup, [
        popup(353, CheckLocation.AgrabahMap, ag),
    ])
    agrabah_chests = graph.add_location(NodeId.AgrabahChests, [
        chest(28, CheckLocation.AgrabahDarkShard, ag),
        chest(29, CheckLocation.AgrabahMythrilShard, ag),
        chest(30, CheckLocation.AgrabahHiPotion, ag),
        chest(132, CheckLocation.AgrabahApBoost, ag),
        chest(133, CheckLocation.AgrabahMythrilStone, ag),
        chest(249, CheckLocation.AgrabahMythrilShard2, ag),
        chest(501, CheckLocation.AgrabahSerenityShard, ag),
    ])
    agrabah = graph.add_location(NodeId.Agrabah, [])
    bazaar_chests = graph.add_location(NodeId.BazaarChests, [
        chest(31, CheckLocation.BazaarMythrilGem, ag),
        chest(32, CheckLocation.BazaarPowerShard, ag),
        chest(33, CheckLocation.BazaarHiPotion, ag),
        chest(134, CheckLocation.BazaarApBoost, ag),
        chest(135, CheckLocation.BazaarMythrilShard, ag),
    ])
    bazaar = graph.add_location(NodeId.Bazaar, [])
    palace_walls_chests = graph.add_location(NodeId.PalaceWallsChests, [
        chest(136, CheckLocation.PalaceWallsSkillRing, ag),
        chest(520, CheckLocation.PalaceWallsMythrilStone, ag),
    ])
    palace_walls = graph.add_location(NodeId.PalaceWalls, [])
    cave_of_wonders_entrance_chests = graph.add_location(NodeId.CaveOfWondersEntranceChests, [
        chest(250, CheckLocation.CaveEntrancePowerStone, ag),
        chest(251, CheckLocation.CaveEntranceMythrilShard, ag),
    ])
    cave_of_wonders_entrance = graph.add_location(NodeId.CaveOfWondersEntrance, [])
    valley_of_stone_chests = graph.add_location(NodeId.ValleyOfStoneChests, [
        chest(35, CheckLocation.ValleyOfStoneMythrilStone, ag),
        chest(36, CheckLocation.ValleyOfStoneApBoost, ag),
        chest(137, CheckLocation.ValleyOfStoneMythrilShard, ag),
        chest(138, CheckLocation.ValleyOfStoneHiPotion, ag),
    ])
    valley_of_stone = graph.add_location(NodeId.ValleyOfStone, [])
    abu_escort = graph.add_location(NodeId.AbuEscort, [
        item_bonus(42, CheckLocation.AbuEscort, ag, vanilla=ability.SummonBoost),
    ])
    chasm_of_challenges_chests = graph.add_location(NodeId.ChasmOfChallengesChests, [
        chest(487, CheckLocation.ChasmOfChallengesCaveOfWondersMap, ag),
        chest(37, CheckLocation.ChasmOfChallengesApBoost, ag),
    ])
    chasm_of_challenges = graph.add_location(NodeId.ChasmOfChallenges, [])
    treasure_room_bonus = graph.add_location(NodeId.TreasureRoomBonus, [
        stat_bonus(46, CheckLocation.TreasureRoomBonus, ag),
    ])
    treasure_room_chests = graph.add_location(NodeId.TreasureRoomChests, [
        chest(502, CheckLocation.TreasureRoomApBoost, ag),
        chest(503, CheckLocation.TreasureRoomSerenityGem, ag),
    ])
    treasure_room = graph.add_location(NodeId.TreasureRoom, [])
    elemental_lords = graph.add_location(NodeId.ElementalLords, [
        item_bonus(37, CheckLocation.ElementalLordsBonus, ag, vanilla=ability.FinishingLeap),
        popup(300, CheckLocation.LampCharm, ag, vanilla=summon.LampCharm),
    ])
    ruined_chamber_chests = graph.add_location(NodeId.RuinedChamberChests, [
        chest(34, CheckLocation.RuinedChamberTornPages, ag, vanilla=misc.TornPages),
        chest(486, CheckLocation.RuinedChamberRuinsMap, ag),
    ])
    ruined_chamber = graph.add_location(NodeId.RuinedChamber, [])
    genie_jafar = graph.add_location(NodeId.GenieJafar, [
        item_bonus(15, CheckLocation.GenieJafarBonus, ag, vanilla=magic.Fire),
        popup(303, CheckLocation.WishingLamp, ag, vanilla=keyblade.WishingLamp),
    ])
    lexaeus = graph.add_location(NodeId.Lexaeus, [
        stat_bonus(65, CheckLocation.LexaeusBonus, [ag, locationType.AS]),
        popup(545, CheckLocation.LexaeusStrengthBeyondStrength, [ag, locationType.AS]),
    ])
    data_lexaeus = graph.add_location(NodeId.DataLexaeus, [
        popup(550, CheckLocation.DataLexaeus, [ag, locationType.DataOrg]),
    ])

    graph.register_superboss(data_lexaeus)

    graph.add_edge(agrabah, agrabah_chests)
    graph.add_edge(bazaar, bazaar_chests)
    graph.add_edge(palace_walls, palace_walls_chests)
    graph.add_edge(cave_of_wonders_entrance, cave_of_wonders_entrance_chests)
    graph.add_edge(valley_of_stone, valley_of_stone_chests)
    graph.add_edge(chasm_of_challenges, chasm_of_challenges_chests)
    graph.add_edge(treasure_room, treasure_room_chests)
    graph.add_edge(ruined_chamber, ruined_chamber_chests)

    if not graph.reverse_rando:
        graph.add_edge(START_NODE, agrabah_map_popup)
        graph.add_edge(agrabah_map_popup, agrabah)
        graph.add_edge(agrabah, bazaar)
        graph.add_edge(bazaar, palace_walls)
        graph.add_edge(palace_walls, cave_of_wonders_entrance)
        graph.add_edge(cave_of_wonders_entrance, valley_of_stone)
        graph.add_edge(valley_of_stone, abu_escort)
        graph.add_edge(abu_escort, chasm_of_challenges, RequirementEdge(battle=True))
        graph.add_edge(chasm_of_challenges, treasure_room_bonus, RequirementEdge(battle=True))
        graph.add_edge(treasure_room_bonus, treasure_room)
        graph.add_edge(treasure_room, elemental_lords, RequirementEdge(battle=True))
        graph.add_edge(elemental_lords, ruined_chamber, RequirementEdge(battle=True))
        graph.add_edge(ruined_chamber, genie_jafar, RequirementEdge(battle=True))
        graph.add_edge(genie_jafar, lexaeus, RequirementEdge(battle=True))
        graph.add_edge(lexaeus, data_lexaeus)
        graph.register_superboss(lexaeus)
        graph.register_first_boss(elemental_lords)
        graph.register_last_story_boss(genie_jafar)

        # Puzzle pieces (regular graph only for now)
        agrabah_duality_piece_5 = graph.add_location(NodeId.AgrabahDualityPiece5, [
            puzzle_piece(0, CheckLocation.AgrabahDualityPiece5, ag, pieces.DualityPiece),
        ])
        agrabah_frontier_piece_3 = graph.add_location(NodeId.AgrabahFrontierPiece3, [
            puzzle_piece(1, CheckLocation.AgrabahFrontierPiece3, ag, pieces.FrontierPiece),
        ])
        bazaar_frontier_piece_9 = graph.add_location(NodeId.BazaarFrontierPiece9, [
            puzzle_piece(2, CheckLocation.BazaarFrontierPiece9, ag, pieces.FrontierPiece),
        ])
        valley_of_stone_frontier_piece_10 = graph.add_location(NodeId.ValleyOfStoneFrontierPiece10, [
            puzzle_piece(7, CheckLocation.ValleyOfStoneFrontierPiece10, ag, pieces.FrontierPiece),
        ])
        treasure_room_daylight_piece_6 = graph.add_location(NodeId.TreasureRoomDaylightPiece6, [
            puzzle_piece(5, CheckLocation.TreasureRoomDaylightPiece6, ag, pieces.DaylightPiece),
        ])
        chasm_of_challenges_daylight_piece_10 = graph.add_location(NodeId.ChasmOfChallengesDaylightPiece10, [
            puzzle_piece(10, CheckLocation.ChasmOfChallengesDaylightPiece10, ag, pieces.DaylightPiece),
        ])
        chasm_of_challenges_daylight_piece_11 = graph.add_location(NodeId.ChasmOfChallengesDaylightPiece11, [
            puzzle_piece(9, CheckLocation.ChasmOfChallengesDaylightPiece11, ag, pieces.DaylightPiece),
        ])
        cave_entrance_daylight_piece_29 = graph.add_location(NodeId.CaveEntranceDaylightPiece29, [
            puzzle_piece(4, CheckLocation.CaveEntranceDaylightPiece29, ag, pieces.DaylightPiece),
        ])
        sandswept_ruins_daylight_piece_35 = graph.add_location(NodeId.SandsweptRuinsDaylightPiece35, [
            puzzle_piece(12, CheckLocation.SandsweptRuinsDaylightPiece35, ag, pieces.DaylightPiece),
        ])
        chasm_of_challenges_daylight_piece_37 = graph.add_location(NodeId.ChasmOfChallengesDaylightPiece37, [
            puzzle_piece(8, CheckLocation.ChasmOfChallengesDaylightPiece37, ag, pieces.DaylightPiece),
        ])
        sandswept_ruins_daylight_piece_41 = graph.add_location(NodeId.SandsweptRuinsDaylightPiece41, [
            puzzle_piece(11, CheckLocation.SandsweptRuinsDaylightPiece41, ag, pieces.DaylightPiece),
        ])
        sandswept_ruins_sunset_piece_18 = graph.add_location(NodeId.SandsweptRuinsSunsetPiece18, [
            puzzle_piece(13, CheckLocation.SandsweptRuinsSunsetPiece18, ag, pieces.SunsetPiece),
        ])
        treasure_room_sunset_piece_23 = graph.add_location(NodeId.TreasureRoomSunsetPiece23, [
            puzzle_piece(6, CheckLocation.TreasureRoomSunsetPiece23, ag, pieces.SunsetPiece),
        ])
        bazaar_sunset_piece_41 = graph.add_location(NodeId.BazaarSunsetPiece41, [
            puzzle_piece(3, CheckLocation.BazaarSunsetPiece41, ag, pieces.SunsetPiece),
        ])
        graph.add_edge(agrabah, agrabah_duality_piece_5)
        graph.add_edge(agrabah, agrabah_frontier_piece_3)
        graph.add_edge(bazaar, bazaar_frontier_piece_9)
        graph.add_edge(valley_of_stone, valley_of_stone_frontier_piece_10)
        graph.add_edge(treasure_room, treasure_room_daylight_piece_6)
        graph.add_edge(chasm_of_challenges, chasm_of_challenges_daylight_piece_10)
        graph.add_edge(chasm_of_challenges, chasm_of_challenges_daylight_piece_11)
        graph.add_edge(cave_of_wonders_entrance, cave_entrance_daylight_piece_29)
        graph.add_edge(ruined_chamber, sandswept_ruins_daylight_piece_35)
        graph.add_edge(chasm_of_challenges, chasm_of_challenges_daylight_piece_37)
        graph.add_edge(ruined_chamber, sandswept_ruins_daylight_piece_41)
        graph.add_edge(ruined_chamber, sandswept_ruins_sunset_piece_18)
        graph.add_edge(treasure_room, treasure_room_sunset_piece_23)
        graph.add_edge(bazaar, bazaar_sunset_piece_41)
    else:
        graph.add_edge(START_NODE, agrabah)
        graph.add_edge(agrabah, bazaar)
        graph.add_edge(bazaar, palace_walls)
        graph.add_edge(palace_walls, ruined_chamber,RequirementEdge(battle=True))
        graph.add_edge(ruined_chamber, genie_jafar, RequirementEdge(battle=True))
        graph.add_edge(genie_jafar, lexaeus, RequirementEdge(battle=True))
        graph.add_edge(lexaeus, agrabah_map_popup)
        graph.add_edge(agrabah_map_popup, cave_of_wonders_entrance)
        graph.add_edge(cave_of_wonders_entrance, valley_of_stone)
        graph.add_edge(valley_of_stone, abu_escort)
        graph.add_edge(abu_escort, chasm_of_challenges, RequirementEdge(battle=True))
        graph.add_edge(chasm_of_challenges, treasure_room_bonus, RequirementEdge(battle=True))
        graph.add_edge(treasure_room_bonus, treasure_room)
        graph.add_edge(treasure_room, elemental_lords, RequirementEdge(battle=True))
        graph.add_edge(elemental_lords, data_lexaeus, RequirementEdge(battle=True))
        graph.register_first_boss(genie_jafar)
        graph.register_last_story_boss(elemental_lords)

from enum import StrEnum

VANILLA = "vanilla"
RANDOMIZE_ONE = "rand1"
RANDOMIZE_ALL = "randAll"
RANDOMIZE_IN_GAME_ONLY = "randInGameOnly"
RANDOMIZE_CUSTOM_ONLY = "randCustomOnly"


class locationType(StrEnum):
    LoD = "Land of Dragons"
    BC = "Beast's Castle"
    HB = "Hollow Bastion"
    CoR = "Cavern of Remembrance"
    TT = "Twilight Town"
    TWTNW = "The World That Never Was"
    SP = "Space Paranoids"
    Atlantica = "Atlantica"
    PR = "Port Royal"
    OC = "Olympus Coliseum"
    OCCups = "Olympus Cups"
    OCParadoxCup = "Hades Paradox Cup"
    Agrabah = "Agrabah"
    HT = "Halloween Town"
    PL = "Pride Lands"
    DC = "Disney Castle / Timeless River"
    HUNDREDAW = "Hundred Acre Wood"
    STT = "Simulated Twilight Town"
    AS = "Absent Silhouettes"
    Sephi = "Sephiroth"
    LW = "Lingering Will (Terra)"
    Mush13 = "Mushroom 13"
    DataOrg = "Data Organization XIII"
    FormLevel = "Form Levels"
    Level = "Level"
    FormLevel1 = "Level1Form"
    SummonLevel = "SummonLevel"
    Free = "Garden of Assemblage"
    Critical = "Critical Bonuses"
    Puzzle = "Puzzle"
    PuzzlePiece = "Puzzle Pieces"
    WeaponSlot = "Slot"
    TTR = "Transport to Remembrance"
    SYNTH = "Synthesis"
    SHOP = "Shop"
    Creations = "Creations"


class locationCategory(StrEnum):
    CHEST = "Chest"
    POPUP = "Popup"
    CREATION = "Creation"
    ITEMBONUS = "Item Bonus"
    STATBONUS = "Stat Bonus"
    HYBRIDBONUS = "Item and Stat Bonus"
    DOUBLEBONUS = "Double Stat Bonus"
    LEVEL = "Level"
    SUMMONLEVEL = "Summon Level"
    VALORLEVEL = "Valor Level"
    WISDOMLEVEL = "Wisdom Level"
    LIMITLEVEL = "Limit Level"
    MASTERLEVEL = "Master Level"
    FINALLEVEL = "Final Level"
    WEAPONSLOT = "Weapon Slot"
    PUZZLEPIECE = "Puzzle Piece"

    @staticmethod
    def bonus_categories():
        return [
            locationCategory.DOUBLEBONUS,
            locationCategory.HYBRIDBONUS,
            locationCategory.ITEMBONUS,
            locationCategory.STATBONUS,
        ]


class itemDifficulty(StrEnum):
    SUPEREASY = "Super Easy"
    EASY = "Easy"
    SLIGHTLY_EASY = "Slightly Easy"
    NORMAL = "Normal"
    SLIGHTLY_HARD = "Slightly Hard"
    HARD = "Hard"
    VERYHARD = "Very Hard"
    INSANE = "Insane"
    NIGHTMARE = "Nightmare"

    
class itemBias(StrEnum):
    VERY_EARLY = "Very Early"
    EARLY = "Early"
    SLIGHTLY_EARLY = "Slightly Early"
    NOBIAS = "No Bias"
    SLIGHTLY_LATE = "Slightly Late"
    LATE = "Late"
    VERY_LATE = "Very Late"
    SUPER_LATE = "Very Very Late"
    NIGHTMARE = "As Late as Possible"


class locationDepth(StrEnum):
    Anywhere = "Anywhere"
    NonSuperboss = "SecondVisit"  # Keep an old naming for compatibility
    FirstVisit = "FirstVisit"
    FirstBoss = "FirstBoss"
    SecondVisitOnly = "SecondVisitOnly"
    LastStoryBoss = "SecondBoss"  # Keep an old naming for compatibility
    Superbosses = "DataFight"  # Keep an old naming for compatibility
    NoFirstVisit = "NoFirstVisit"
    NoSecondVisit = "NoSecondVisit"


def location_depth_choices() -> dict[locationDepth, str]:
    return {
        locationDepth.Anywhere: "Anywhere",
        locationDepth.NonSuperboss: "Non-Superboss",
        locationDepth.FirstVisit: "First Visit",
        locationDepth.FirstBoss: "First Visit Boss",
        locationDepth.SecondVisitOnly: "Second Visit",
        locationDepth.LastStoryBoss: "Last Story Boss",
        locationDepth.Superbosses: "Superbosses",
        locationDepth.NoFirstVisit: "Non First Visits",
        locationDepth.NoSecondVisit: "Non Second Visits",
    }


class expCurve(StrEnum):
    DAWN = "Dawn"
    MIDDAY = "Midday"
    DUSK = "Dusk"

    @staticmethod
    def from_name(name: str):
        return next(c for c in expCurve if c.name == name)


class itemType(StrEnum):
    PROOF_OF_CONNECTION = "Proof of Connection"
    PROOF_OF_PEACE = "Proof of Peace"
    PROOF_OF_NONEXISTENCE = "Proof of Nonexistence"
    PROMISE_CHARM = "Promise Charm"
    FIRE = "Fire"
    BLIZZARD = "Blizzard"
    THUNDER = "Thunder"
    CURE = "Cure"
    MAGNET = "Magnet"
    REFLECT = "Reflect"
    GROWTH_ABILITY = "Growth Ability"
    ACTION_ABILITY = "Action Ability"
    SUPPORT_ABILITY = "Support Ability"
    TORN_PAGE = "Torn Page"
    KEYBLADE = "Keyblade"
    STAFF = "Staff"
    DONALD_ABILITY = "Donald Ability"
    GOOFY_ABILITY = "Goofy Ability"
    SHIELD = "Shield"
    ARMOR = "Armor"
    ACCESSORY = "Accessory"
    ITEM = "Item"
    FORM = "Form"
    MAP = "Map"
    RECIPE = "Recipe"
    SUMMON = "Summon"
    REPORT = "Report"
    KEYITEM = "KeyItem"
    STORYUNLOCK = "Story Unlock"
    MUNNY_POUCH = "Munny Pouch"
    MANUFACTORYUNLOCK = "Manufactory Unlock"
    TROPHY = "OC Trophy"
    OCSTONE = "Olympus Stone"
    GAUGE = "Gauge Up"
    SLOT = "Slot Up"
    SYNTH = "SYNTH"
    MULTIWORLD = "MultiWorld"
    PIECE="Puzzle Piece"
    OBJECTIVE="Objective"


class itemRarity(StrEnum):
    COMMON = "Common"
    UNCOMMON = "Uncommon"
    RARE = "Rare"
    MYTHIC = "Mythic"


class SoraLevelOption(StrEnum):
    LEVEL_1 = "Level"
    LEVEL_50 = "ExcludeFrom50"
    LEVEL_99 = "ExcludeFrom99"


class AbilityPoolOption(StrEnum):
    DEFAULT = "default"
    RANDOMIZE = "randomize"
    RANDOMIZE_SUPPORT = "randomize support"
    RANDOMIZE_STACKABLE = "randomize stackable"


class ItemAccessibilityOption(StrEnum):
    ALL = "all"
    BEATABLE = "beatable"


class SoftlockPreventionOption(StrEnum):
    DEFAULT = "default"
    REVERSE = "reverse"
    BOTH = "both"


class DisableFinalOption(StrEnum):
    DEFAULT = "default"
    NO_ANTIFORM = "no_antiform"
    NO_FINAL = "no_final"


class BattleLevelOption(StrEnum):
    NORMAL = "Normal"
    SHUFFLE = "Shuffle"
    OFFSET = "Offset"
    RANDOM_WITHIN_RANGE = "Within Range of Normal"
    RANDOM_MAX_50 = "Random"  # Old enum naming kept for compatibility
    SCALE_TO_50 = "Scale to 50"
    SPHERE_SCALING = "Scale to Spheres"


class ObjectivePoolOption(StrEnum):
    ALL = "All Objectives"
    BOSSES = "Bosses Only"
    LASTSTORY = "Last Story Check"
    NOBOSSES = "Everything but Bosses"
    HITLIST = "Spike Hit List"


class LevelUpStatBonus(StrEnum):
    STRENGTH = "Strength"
    MAGIC = "Magic"
    DEFENSE = "Defense"
    AP = "AP"


class HintType(StrEnum):
    DISABLED = "Disabled"
    JSMARTEE = "JSmartee"
    SHANANAS = "Shananas"
    PATH = "Path"
    POINTS = "Points"
    SPOILER = "Spoiler"


class FinalDoorRequirement(StrEnum):
    THREE_PROOF = "Three Proofs"
    OBJECTIVES = "Objectives"
    EMBLEMS = "Emblems"

from typing import List

from Class.exceptions import RandomizerExceptions, SettingsException
from Class.randomUtils import random_seed_name
from Class.seedSettings import ExtraConfigurationData
from Module.RandomizerSettings import RandomizerSettings
from Module.hints import Hints
from Module.multiworld import MultiWorld, MultiWorldConfig
from Module.newRandomize import Randomizer
from Module.seedEvaluation import LocationInformedSeedValidator
from Module.zipper import SeedZip, SeedZipResult


def check_platform_support(settings: RandomizerSettings, extra_data: ExtraConfigurationData):
    """Settings that only work on some platforms. Checked once, before any generation attempt."""
    if settings.puzzle_piece_rando and extra_data.platform != "PC":
        raise SettingsException("Puzzle piece randomization requires the PC version of the game")


def generateSeed(
    settings: RandomizerSettings, extra_data: ExtraConfigurationData
) -> SeedZipResult:
    check_platform_support(settings, extra_data)
    last_errors = []
    for attempt in range(50):
        newSeedValidation = LocationInformedSeedValidator()
        try:
            randomizer = Randomizer(settings,attempt_number=attempt)
            location_spheres = newSeedValidation.validate_seed(
                settings, randomizer
            )
            # hints = Hints.generate_hints(randomizer, settings)
            hints = Hints.generate_hints_v2(randomizer, settings)
            zipper = SeedZip(
                settings, randomizer, hints, extra_data, location_spheres
            )
            return zipper.create_zip()
        except RandomizerExceptions as e:
            settings.random_seed = random_seed_name()
            settings.create_full_seed_string()
            last_errors.append(e)
            continue
    raise max(set(last_errors), key=last_errors.count)

def generateSeedCLI(
    settings: RandomizerSettings, extra_data: ExtraConfigurationData
) -> str:
    check_platform_support(settings, extra_data)
    last_error = None
    for attempt in range(50):
        newSeedValidation = LocationInformedSeedValidator()
        try:
            randomizer = Randomizer(settings, attempt_number=attempt)
            location_spheres = newSeedValidation.validate_seed(
                settings, randomizer, False
            )
            # hints = Hints.generate_hints(randomizer, settings)
            hints = Hints.generate_hints_v2(randomizer, settings)
            zipper = SeedZip(
                settings, randomizer, hints, extra_data, location_spheres
            )
            return zipper.make_spoiler_without_zip()
        except RandomizerExceptions as e:
            settings.random_seed = random_seed_name()
            settings.create_full_seed_string()
            last_error = e
            continue
    raise last_error


def generateMultiWorldSeed(
    settingsSet: List[RandomizerSettings], extra_data: ExtraConfigurationData
) -> list[SeedZipResult]:
    for player_settings in settingsSet:
        check_platform_support(player_settings, extra_data)
    newSeedValidation = LocationInformedSeedValidator()
    randomizers = []
    unreachables = []
    last_error = None

    for player_settings in settingsSet:
        for attempt in range(50):
            try:
                last_error = None
                randomizer = Randomizer(player_settings)
                unreachable = newSeedValidation.validate_seed(
                    player_settings, randomizer
                )
                randomizers.append(randomizer)
                unreachables.append(unreachable)

                break
            except RandomizerExceptions as e:
                player_settings.random_seed = random_seed_name()
                player_settings.create_full_seed_string()
                last_error = e
                continue
        if last_error is not None:
            raise last_error

    # each individual randomization is done and valid, now we can mix the item pools
    m = MultiWorld(randomizers, MultiWorldConfig(settingsSet[0]))

    seed_outputs: list[SeedZipResult] = []
    for settings, randomizer, unreachable in zip(
        settingsSet, randomizers, unreachables
    ):
        hints = Hints.generate_hints_v2(randomizer, settings)
        zipper = SeedZip(
            settings, randomizer, hints, extra_data, unreachable, m.multi_output
        )
        seed_outputs.append(zipper.create_zip())

    return seed_outputs

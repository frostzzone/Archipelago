from __future__ import annotations

from typing import TYPE_CHECKING

from itertools import combinations

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

from .data import origin_region, levels_list, ranks_list, GAME, marathons, tangent_list, achivement_list, inversed_game

from .locations import level_dict, fish_locations

current_levels = []

#from .options import HardMode

if TYPE_CHECKING:
    from .world import BeatblockWorld

def set_all_rules(world: BeatblockWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: BeatblockWorld) -> None:
    # Theres NOT only the fish entrance 

    for atom in GAME:
        # print("Adding atom key for: ", atom)
        region = world.get_region(atom)
        world.set_rule(region, Has(f"{atom} Key"))

    if world.options.fishsanity.value:
        fishing_room = world.get_entrance("fishing special")
        world.set_rule(fishing_room, Has("Fishing Rod"))

    # Intro_atom = world.get_region("Intro")
    # world.set_rule(Intro_atom, Has("Intro Key"))

    # Mines_atom = world.get_region("Mines")
    # world.set_rule(Mines_atom, Has("Mines Key"))

    # Bounces_atom = world.get_region("Bounces")
    # world.set_rule(Bounces_atom, Has("Bounces Key"))

    # Inverses_atom = world.get_region("Inverses")
    # world.set_rule(Inverses_atom, Has("Inverses Key"))

    # Sides_atom = world.get_region("Sides")
    # world.set_rule(Sides_atom, Has("Sides Key"))

    # Fusion_atom = world.get_region("Fusion")
    # world.set_rule(Fusion_atom, Has("Fusion Key"))

    # Master_atom = world.get_region("Master")
    # world.set_rule(Master_atom, Has("Master Key"))

    # Collab_atom = world.get_region("Collab")
    # world.set_rule(Collab_atom, Has("Collab Key"))

    # if world.options.fishsanity.value:
    #     fishing_room = world.get_entrance("fishing special")
    #     can_fish = Has("Fishing Rod")
    #     world.set_rule(fishing_room, can_fish)

def set_all_location_rules(world: BeatblockWorld) -> None:
    # THE PAIN OF STUPID LOOKING CODE

    # NOT TODO: Add multi level completion condition ( Master Atom Unlocks )
    # Levels location rules

    ### Level dictionary
    # { item_name: [ location, location, ...]}
    # print("Levels: ", level_dict)
    victory_location = levels_list[world.options.goal_level.value]
    victory_rank = ranks_list[world.options.goal_rank.value]

    for loc in level_dict:
        # { atom: "BLAH", level: "BLAH", ranks: ["BLAH", "BLAH"] }
        atom_unlocked = Has(level_dict[loc]["atom"] + " Key")
        level_unlocked = Has(level_dict[loc]["level"])

        for rank in level_dict[loc]["ranks"]:
            location = world.get_location(rank)
            # if tutorial ranks, they dont need anything so unlocked by default

            if loc == "Tutorial":
                # print("Tutorial rank | ", rank)
                world.set_rule(location, lambda state: True)

            # Require at least 3 other songs from goal atom
            else:
                world.set_rule(location, atom_unlocked & level_unlocked)
        
        if loc == "Tutorial":
            location.item_rule = lambda item: item.name != "Fishing Rod"
            
    

    # for level_name, level_locations in level_dict.items():
    #     level_unlocked = Has(level_name)
    #     for location_name in level_locations:
    #         location = world.get_location(location_name)
    #         # world.set_rule(location, level_unlocked)

    #         world.set_rule(
    #             location,
    #             lambda state, level=level_name: state.has(level, world.player)
    #         )
    
    # Fish location rules
    if world.options.fishsanity.value:
        for location_name in fish_locations:
            location = world.get_location(location_name)
            world.set_rule(location, Has("Fishing Rod"))
    
    # Marathon location rules
    if world.options.marathonsanity.value:
        for marathon in marathons:
            m = marathons[marathon]
            marathon_location = world.get_location(f"Marathon {marathon}")

            hasThings = None
            # Atoms keys
            for atom in m["atoms"]:
                if hasThings is not None:
                    hasThings = hasThings & Has(f"{atom} Key")
                else:
                    hasThings = Has(f"{atom} Key")

            # Levels
            for level in m["levels"]:
                hasThings = hasThings & Has(level)


    # Achievements edge cases
    if world.options.achievements.value:
        for achivement in achivement_list:
            # Skip it...
            if achivement == "ladybug castle" and not world.options.ladybug.value:
                continue

            achivement_location = world.get_location(f"Achievement {achivement}")

            if achivement == "ladybug castle" and world.options.ladybug.value:
                world.set_rule(achivement_location, Has("Ladybug Castle") & Has("Bounces Key"))

            elif achivement == "why should crowns worry":
                world.set_rule(achivement_location, Has("DAMOCLISM") & Has("Master Key"))

            elif achivement == "minefield":
                world.set_rule(achivement_location, Has("Through the Static") & Has("Mines Key"))

            elif achivement == "comedy area":
                hasComedy = None
                for tangent in tangent_list:
                    if hasComedy is None:
                        hasComedy = Has(tangent["level"]) & Has(f"{tangent["atom"]} Key")
                    else:
                        hasComedy = hasComedy | (Has(tangent["level"]) & Has(f"{tangent["atom"]} Key"))

                world.set_rule(achivement_location, hasComedy)

    current_levels = [
        level
        for level in GAME[inversed_game[victory_location]]
        if level != victory_location
    ]

    possible_pairs = list(combinations(current_levels, 3))

    can_complete_game = Has(victory_location) & Has(inversed_game[victory_location] + " Key")

    # At least 3 of the levels
    bonus_checks = None
    for group in possible_pairs:
        level_check = None
        for level in group:
            if level_check is None:
                level_check = Has(level)
            else:
                level_check = level_check & Has(level)

        if bonus_checks is None:
            bonus_checks = level_check
        else:
            bonus_checks = bonus_checks | level_check

    can_complete_game = can_complete_game & bonus_checks

    final_level = world.get_location(victory_location + " Get " + victory_rank)
    world.set_rule(final_level, can_complete_game)

def set_completion_condition(world: BeatblockWorld) -> None:
    
    world.set_completion_rule(Has("Victory"))
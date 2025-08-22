#%% 
import pandas as pd
import enum 
import random
#%%
class EncounterVictoriesbyDifficulty(enum.IntEnum):
    TRIVIAL = 0
    EASY = 1
    STANDARD = 1 
    HARD = 2
    EXTREME = 3
#%%
class Ability:
    def echelon_from_level(level: int) -> int:
        if level <= 3:  return 1
        if level <= 6:  return 2
        if level <= 9:  return 3
        return 4

    # ----- Archetypical abilities catalog -----
    ability_archetypes= {
        "Signature Strike": {
            "description": "The creature’s defining attack.",
            "echelon": {
                1: "Single-target damage; modest potency.",
                2: "Adds a rider (push/bleed/daze) or higher damage.",
                3: "AoE or multi-target variant; stronger rider.",
                4: "Cinematic AoE and/or stacking conditions."
            },
            "notes": ["Always present; damage type varies by creature."],
            "tags": ["core", "attack"]
        },
        "Triggered Counter": {
            "description": "React to an enemy action with a strike or effect.",
            "echelon": {
                1: "Simple extra strike or reposition.",
                2: "Partially negates the triggering effect.",
                3: "Reflects/redirects the effect; mirrors heals/buffs.",
                4: "Suppresses abilities or punishes groups on trigger."
            },
            "tags": ["reaction", "control"]
        },
        "Battlefield Control": {
            "description": "Alter terrain or positioning to shape the fight.",
            "echelon": {
                1: "Small push/pull; minor terrain change.",
                2: "Create zones with one condition (save ends).",
                3: "Sustained zones or wide repositioning.",
                4: "Battlefield-wide suppression or multiple hazards."
            },
            "tags": ["control", "terrain"]
        },
        "Crowd Debilitation": {
            "description": "Impose conditions on multiple enemies.",
            "echelon": {
                1: "Single target; mild condition.",
                2: "Area with one condition (save ends).",
                3: "Multi-condition lockdowns.",
                4: "Resource stripping / resistance bypass / wide suppression."
            },
            "tags": ["debuff", "control"]
        },
        "Aura of Power": {
            "description": "Passive field that buffs allies or hinders foes.",
            "echelon": {
                1: "Small local buff/debuff.",
                2: "Forces saves when starting nearby.",
                3: "Large zone; allies gain buffs too.",
                4: "Mass suppression or extra ally actions."
            },
            "tags": ["aura", "passive"]
        },
        "Survivability Feature": {
            "description": "Refuses to die at 0 Stamina.",
            "echelon": {
                1: "Small buffer / drop-to-1 instead of 0.",
                2: "Fight-on below 0; gains a boost.",
                3: "Phase change / empowered mode.",
                4: "Resurrection, split forms, or death-triggered buffs."
            },
            "tags": ["defense", "boss"]
        },
        "Villain Actions": {
            "description": "Once/encounter set-piece moves (opener → ult).",
            "echelon": {
                1: "Opener: damage or minion summon.",
                2: "Mid: crowd control / reposition.",
                3: "Dominance: suppress edges, big shifts.",
                4: "Ultimate: devastating AoE / encounter-wide effects."
            },
            "tags": ["boss", "once-per-encounter"]
        },
        "Predator Instincts": {
            "description": "Exploit weakened or conditioned targets.",
            "echelon": {
                1: "Advantage vs. one condition (bleed/prone).",
                2: "Extra damage when condition present.",
                3: "Chain attacks or forced movement on proc.",
                4: "Executes, drains resources, refreshes on kill."
            },
            "tags": ["execution", "synergy"]
        }
    }

    def __init__(self,
                 level: int = 1):
        chosen_ability = random.choice(list(Ability.ability_archetypes.keys()))
        self.level = level
        self.name = chosen_ability
        self.description = Ability.ability_archetypes[chosen_ability]['description']
        self.effect = Ability.ability_archetypes[chosen_ability]['echelon'][Ability.echelon_from_level(self.level)]    
# %%

class Creature:
    creature_organizations = ['Minion','Horde','Platoon','Leader','Elite','Solo']
    creature_role = ['Ambusher','Artillery','Brute','Controller','Defender','Harrier','Hexer','Mount','Support']
    power_roll_tier_modifier = {1:0.6, 2:1.1, 3:1.4}
    
    table_organization_role_damage_modifier = pd.DataFrame(data = {'Role/Organization': ['Ambusher','Artillery','Brute','Controller','Defender','Harrier','Hexer','Mount','Support','Elite','Leader','Solo'],
                                                      'Role Modifier': ['+20','+10','+30','+10','+30','+20','+10','+20','+20','+0','+30','+30'],
                                                      'Damage Modifier': ['+1','+1','+1','+0','+0','+0','+0','+0','+0','+1','+1','+2']})
    
    table_organization_modifier = pd.DataFrame(data = {"Role/Organization"  : ["Minion (Stamina only)","Minion","Horde","Platoon","Leader","Elite","Solo (Stamina only)","Solo"],
                                                       "Organization Modifier" : [0.125,0.5,0.5,1,2,2,5,6]})            
    characteristics = {"Might":0,
                       "Agility":0,
                       "Reason":0,
                       "Intuition":0,
                       "Presence":0}

    def __init__(self,
                 level  : int = None,
                 organization : str = None,
                 role : str = None):
        self.level = 1 if level is None else level
        if (self.level >= 1) & (self.level <= 3):
            self.echelon = 1
        elif (self.level >= 4) & (self.level <= 6):
            self.echelon = 2
        elif (self.level >= 7) & (self.level <= 9):
            self.echelon = 3
        elif self.level >= 10:
            self.echelon = 4
        #
        self.organization = random.choice(Creature.creature_organizations) if organization is None else organization
        if role is None:
            self.role = random.choice(Creature.creature_role)
        elif self.organization not in ['Elite','Leader','Solo']:
            self.role = role            
        else:
            self.role = self.organization
        hidden_role = self.role +" - "+ random.choice(['Might','Agility','Reason','Intuition','Presence'])
        ##
        try:
            organization_modifier = Creature.table_organization_modifier.loc[Creature.table_organization_modifier['Role/Organization'] == self.organization,"Organization Modifier"].values[0]
        except:
            raise ValueError (f"{self.organization}") 
        try:
            organization_modifier_stamina = Creature.table_organization_modifier.loc[Creature.table_organization_modifier['Role/Organization'] == self.organization+" (Stamina only)","Organization Modifier"].values[0]
        except:
            organization_modifier_stamina = organization_modifier
        
        role_modifier = int(Creature.table_organization_role_damage_modifier.loc[Creature.table_organization_role_damage_modifier['Role/Organization'] == self.role,"Role Modifier"].values[0])
        damage_modifier = int(Creature.table_organization_role_damage_modifier.loc[Creature.table_organization_role_damage_modifier['Role/Organization'] == self.role,"Role Modifier"].values[0])
        ##
        self.encounter_value = int((((2*self.level) + 4) * organization_modifier))
        self.stamina_base = int(((10*self.level) + role_modifier) * organization_modifier_stamina)
        self.stamina_high = int(self.stamina_base + ((3*self.level)+3))
        #
        if self.organization in ['Leader','Solo']:
            self.value_max_characteristic = 2 + self.echelon if (2 + self.echelon) < 5 else 5
            self.value_potencies_t1 = self.value_max_characteristic - 1 if self.value_max_characteristic - 1 < 6 else 6 
            self.value_potencies_t2 = self.value_max_characteristic - 0 if self.value_max_characteristic - 0 < 6 else 6
            self.value_potencies_t3 = self.value_max_characteristic + 1 if self.value_max_characteristic + 1 < 6 else 6
        else:
            self.value_max_characteristic = 1 + self.echelon
            self.value_potencies_t1 = self.value_max_characteristic - 2
            self.value_potencies_t2 = self.value_max_characteristic - 1
            self.value_potencies_t3 = self.value_max_characteristic - 0
        
        value_min_characteristic = 0 - self.value_max_characteristic
        #
        #Characteristics: 'Might', 'Agility', 'Reason', 'Intuition', 'Presence'
        #Roles: ['Ambusher','Artillery','Brute','Controller','Defender','Harrier','Hexer','Mount','Support']
        self.characteristics = Creature.characteristics.copy()
        if self.role in ['Brute','Defender']:
            self.characteristics['Might'] = self.value_max_characteristic
            self.characteristics[random.choice(['Agility','Reason','Intuition','Presence'])] = value_min_characteristic
            
        elif self.role in ['Artillery','Mount']:
            if random.random() < 0.5:
                self.characteristics['Might'] = self.value_max_characteristic
                self.characteristics[random.choice(['Agility','Reason','Intuition','Presence'])] = value_min_characteristic
            else:
                self.characteristics['Agility'] = self.value_max_characteristic
                self.characteristics[random.choice(['Might','Reason','Intuition','Presence'])] = value_min_characteristic

        elif self.role in ['Ambusher','Artillery','Harrier','Mount']:
            self.characteristics['Agility'] = self.value_max_characteristic
            self.characteristics[random.choice(['Might','Reason','Intuition','Presence'])] = value_min_characteristic
            
        elif self.role in ['Controller','Hexer','Support']:
            self.characteristics[random.choice(['Reason','Intuition','Presence'])] = self.value_max_characteristic
            self.characteristics[random.choice(['Might','Agility'])] = value_min_characteristic
        
        else:
            match hidden_role.split(' - ')[1]:
                case "Might":
                    self.characteristics['Might']       = self.value_max_characteristic
                    self.characteristics['Agility']     = self.value_max_characteristic - 1
                    self.characteristics['Reason']      = self.value_max_characteristic - random.choice(range(1,4))
                    self.characteristics['Intuition']   = self.value_max_characteristic - random.choice(range(1,4))
                    self.characteristics['Presence']    = self.value_max_characteristic - random.choice(range(1,4))
                #
                case "Agility":
                    self.characteristics['Might']       = self.value_max_characteristic - 1
                    self.characteristics['Agility']     = self.value_max_characteristic
                    self.characteristics['Reason']      = self.value_max_characteristic - random.choice(range(1,4))
                    self.characteristics['Intuition']   = self.value_max_characteristic - random.choice(range(1,4))
                    self.characteristics['Presence']    = self.value_max_characteristic - random.choice(range(1,4))
                #
                case "Reason":
                    self.characteristics['Might']       = self.value_max_characteristic - random.choice(range(1,4))
                    self.characteristics['Agility']     = self.value_max_characteristic - random.choice(range(1,4))
                    self.characteristics['Reason']      = self.value_max_characteristic
                    self.characteristics['Intuition']   = self.value_max_characteristic - random.choice(range(1,3))
                    self.characteristics['Presence']    = self.value_max_characteristic - random.choice(range(1,3))
                #
                case "Intuition":
                    self.characteristics['Might']       = self.value_max_characteristic - random.choice(range(1,4))
                    self.characteristics['Agility']     = self.value_max_characteristic - random.choice(range(1,4))
                    self.characteristics['Reason']      = self.value_max_characteristic - random.choice(range(1,3))
                    self.characteristics['Intuition']   = self.value_max_characteristic
                    self.characteristics['Presence']    = self.value_max_characteristic - random.choice(range(1,3))
                #
                case "Presence":
                    self.characteristics['Might']       = self.value_max_characteristic - random.choice(range(1,4))
                    self.characteristics['Agility']     = self.value_max_characteristic - random.choice(range(1,4))
                    self.characteristics['Reason']      = self.value_max_characteristic - random.choice(range(1,3))
                    self.characteristics['Intuition']   = self.value_max_characteristic - random.choice(range(1,3))
                    self.characteristics['Presence']    = self.value_max_characteristic 
                
        # for key in self.characteristics.keys():
        #     if self.characteristics[key] == 0:
        #         self.characteristics[key] = random.choice(range(value_min_characteristic, self.value_max_characteristic+1))
        #     else:
        #         pass
        #
        self.tier_1_damage_intended = round((4 + self.level + damage_modifier) * Creature.power_roll_tier_modifier[1], 0)
        self.tier_2_damage_intended = round((4 + self.level + damage_modifier) * Creature.power_roll_tier_modifier[2], 0)       
        self.tier_3_damage_intended = round((4 + self.level + damage_modifier) * Creature.power_roll_tier_modifier[3], 0)
        
        self.tier_1_damage_minus_target = round((4 + self.level + damage_modifier) * Creature.power_roll_tier_modifier[1] * 1.2, 0)
        self.tier_2_damage_minus_target = round((4 + self.level + damage_modifier) * Creature.power_roll_tier_modifier[2] * 1.2, 0)       
        self.tier_3_damage_minus_target = round((4 + self.level + damage_modifier) * Creature.power_roll_tier_modifier[3] * 1.2, 0)
        
        self.tier_1_damage_plus_target = round((4 + self.level + damage_modifier) * Creature.power_roll_tier_modifier[1] * 0.8, 0)
        self.tier_2_damage_plus_target = round((4 + self.level + damage_modifier) * Creature.power_roll_tier_modifier[2] * 0.8, 0)    
        self.tier_3_damage_plus_target = round((4 + self.level + damage_modifier) * Creature.power_roll_tier_modifier[3] * 0.8, 0)

        if self.organization in ['Horde','Minion']:
            self.tier_1_damage_intended = round(self.tier_1_damage_intended / 2,0)
            self.tier_2_damage_intended = round(self.tier_2_damage_intended / 2,0)
            self.tier_3_damage_intended = round(self.tier_3_damage_intended / 2,0)
        else:
            pass        
        
        self.tier_1_strike_damage_intended = self.tier_1_damage_intended + max(self.characteristics.values())
        self.free_strike_damage_intended   = self.tier_1_strike_damage_intended
        self.tier_2_strike_damage_intended = self.tier_2_damage_intended + max(self.characteristics.values())
        self.tier_3_strike_damage_intended = self.tier_3_damage_intended + max(self.characteristics.values())
        #
        self.common_ability_targets = "One creature or object." if self.role not in ['Elite','Leader','Solo'] else "Two creatures or objects"
        self.abilities = {}
        number_of_abilities = self.level + self.echelon
        for idx in range(1,number_of_abilities+1):
            self.abilities[idx] = Ability(self.level).__dict__


#%% 
class Encounter:
    # Column names: Hero Count
    # Index values: Hero Level
    table_encounter_strength = pd.DataFrame(data={
        1 : [6,8,10,12,14,16,18,20,22,24],
        2 : [12,16,20,24,28,32,36,40,44,48],
        3 : [18,24,30,36,42,48,54,60,66,72],
        4 : [24,32,40,48,56,64,72,80,88,96],
        5 : [30,40,50,60,70,80,90,100,110,120],
        6 : [36,48,60,72,84,96,108,120,132,144],
        7 : [42,56,70,84,98,112,126,140,154,168],
        8 : [48,64,80,96,112,128,144,160,176,192] },
        index = [1,2,3,4,5,6,7,8,9,10])
    
    monster_groups = {'Minion' :{'quantity':8,'slot usage':1},
                      'Horde'   :{'quantity':2,'slot usage':1},
                      'Platoon' :{'quantity':1,'slot usage':1},
                      'Leader'  :{'quantity':1,'slot usage':2},
                      'Elite'   :{'quantity':1,'slot usage':2},
                      'Solo'    :{'quantity':1,'slot usage':"6 + abs(Hero Level - Creature Level)"}}
    
    encounter_objectives = ['Get the Thing!',
                            'Destroy the Thing!',
                            'Save Another',
                            'Escort',
                            'Hold Them Off',
                            'Assault the Defenses',
                            'Stop the Action',
                            'Complete the Action']

    def __init__(self,
                 hero_count: int = 4,
                 hero_level: int = 1, 
                 current_victories: int = 0,
                 encounter_difficulty: str = 'trivial',
                 encounter_objective: str = None):
        #
        if (hero_count < 1) or (hero_count > 8):
            raise ValueError(f("hero_count must be in the range [ 1 - 8 ]"))
        else:
            self.hero_count = hero_count
        
        if hero_count > 6:
            self.hero_count_consideration = "For a party of seven or more heroes, you’ll find that solo creatures don’t quite live up to their name. So give the solo creatures some lackeys or a few more dynamic terrain objects to help them challenge the heroes. If you want to build an encounter using two solo creatures and the EV math works out, just pay attention to the rules about villain actions and avoid having both solos focus fire on the same character at the same time."
        elif hero_count < 4:
            self.hero_count_consideration = "For a party of three or fewer heroes, consider giving those heroes retainers to make up the difference. Parties that small can struggle against solo creatures and big groups of Minion, given how much damage such foes have to spread around each turn."
        else:
            pass
        #    
        if (hero_level < 1) or (hero_level > 10):
            raise ValueError(f("hero_level must be in the range [ 1 - 10 ]"))
        else:
            self.hero_level = hero_level
        #
        self.current_victories = current_victories
        #
        self.hero_count = int(self.hero_count + (self.current_victories / 2 if (self.current_victories % 2 == 0) & (self.current_victories != 0) else 0))
        #
        if encounter_difficulty.upper() not in list(EncounterVictoriesbyDifficulty._member_map_.keys()):
            raise ValueError(f"encounter_difficulty must be one of {list(EncounterVictoriesbyDifficulty._member_map_.keys())}.")
        else:
            self.encounter_difficulty = encounter_difficulty

        match self.encounter_difficulty.upper():
            case 'TRIVIAL':
                encounter_budget_low = 0
                encounter_budget_high = Encounter.table_encounter_strength.at[hero_level, hero_count-1]
                self.encounter_budget = "<"+str(encounter_budget_high)

                self.hero_slots = self.hero_count - 2
                self.min_creature_level = 1
                self.max_creature_level = self.hero_level
            #
            case 'EASY':
                encounter_budget_low = Encounter.table_encounter_strength.at[hero_level, hero_count-1]
                encounter_budget_high = Encounter.table_encounter_strength.at[hero_level, hero_count]
                self.encounter_budget = ">="+str(encounter_budget_low) + ", <" + str(encounter_budget_high)

                self.hero_slots = self.hero_count - 1
                self.min_creature_level = self.hero_level
                self.max_creature_level = self.hero_level + 1 
            #
            case 'STANDARD':
                encounter_budget_low = Encounter.table_encounter_strength.at[hero_level, hero_count]
                encounter_budget_high = Encounter.table_encounter_strength.at[hero_level, hero_count+1]
                self.encounter_budget = ">="+str(encounter_budget_low) + ", <" + str(encounter_budget_high)

                if random.choice(range(1,10)) <= 5:
                    self.hero_slots = self.hero_count
                    self.min_creature_level = self.hero_level
                    self.max_creature_level = self.hero_level + 1 
                else:
                    self.hero_slots = self.hero_count + 1
                    self.min_creature_level = self.hero_level
                    self.max_creature_level = self.hero_level
            #
            case 'HARD':
                encounter_budget_low = Encounter.table_encounter_strength.at[hero_level, hero_count+1]
                encounter_budget_high = Encounter.table_encounter_strength.at[hero_level, hero_count+3]
                self.encounter_budget = ">="+str(encounter_budget_low) + ", <" + str(encounter_budget_high)
                
                self.hero_slots = self.hero_count + 2
                self.min_creature_level = self.hero_level
                self.max_creature_level = self.hero_level + 2
            #
            case 'EXTREME':
                encounter_budget_high = Encounter.table_encounter_strength.at[hero_level, hero_count+3]
                self.encounter_budget = ">="+str(encounter_budget_high)
                
                self.hero_slots = self.hero_count + 4
                self.min_creature_level = self.hero_level
                self.max_creature_level = self.hero_level + 2
            #
        #
        self.creature_slots = {}
        slots_used = 0
        attempts = 0
        while (slots_used < self.hero_slots):
            creature_level = random.choice([self.min_creature_level, self.max_creature_level])
            slot_type = random.choice(list(Encounter.monster_groups.keys()))
            if slot_type == 'Solo':
                slots_cost = 6 + abs(self.hero_level - creature_level)
            else:
                slots_cost = Encounter.monster_groups[slot_type]['slot usage']
            generated_creature = Creature(level=creature_level,organization=slot_type)
            #
            if slots_used + slots_cost > self.hero_slots:
                slots_used += 0
                if attempts > 10:
                    break
            else:
                self.creature_slots[slot_type] = {"level":creature_level,
                                                  "quantity":Encounter.monster_groups[slot_type]['quantity'],
                                                  "slot usage":slots_cost,
                                                  "Creature":generated_creature,
                                                  "Creature EV":generated_creature.encounter_value}
                slots_used += slots_cost
            #

        self.encounter_objective = random.choice(Encounter.encounter_objectives)
        
        match self.encounter_objective:
            case 'Get the Thing!':
                self.thing = 'Usually 1T, or the size of a Pixie.'
                self.thing_state = random.choice(['held','hidden','unattended'])
                self.map_advice = 'Hide the "Thing" in a defended, hard-to-escape spot on a large map.'
                # "No ≥1/3 EV guardian/trap: –1 category; hidden/held: +1 category."
                for creature in self.creature_slots:
                    self.creature_slots[creature]['Creature EV']

            case 'Destroy the Thing!':
                pass
            case 'Save Another':
                pass
            case 'Escort':
                pass
            case 'Hold Them Off':
                pass
            case 'Assault the Defenses':
                pass
            case 'Stop the Action':
                pass
            case 'Complete the Action':
                pass

            
        
# %%

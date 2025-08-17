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
class Encounter:
    # Column names: Hero Count
    # Index values: Hero Level
    df_encounter_strength = pd.DataFrame(data={
        1 : [6,8,10,12,14,16,18,20,22,24],
        2 : [12,16,20,24,28,32,36,40,44,48],
        3 : [18,24,30,36,42,48,54,60,66,72],
        4 : [24,32,40,48,56,64,72,80,88,96],
        5 : [30,40,50,60,70,80,90,100,110,120],
        6 : [36,48,60,72,84,96,108,120,132,144],
        7 : [42,56,70,84,98,112,126,140,154,168],
        8 : [48,64,80,96,112,128,144,160,176,192] },
        index = [1,2,3,4,5,6,7,8,9,10])
    
    def __init__(self,
                 hero_count: int = 4,
                 hero_level: int = 1, 
                 current_victories: int = 0,
                 encounter_difficulty: str = 'trivial'):
        #
        if (hero_count < 1) or (hero_count > 8):
            raise ValueError(f("hero_count must be in the range [ 1 - 8 ]"))
        else:
            self.hero_count = hero_count
        #    
        if (hero_level < 1) or (hero_level > 10):
            raise ValueError(f("hero_level must be in the range [ 1 - 10 ]"))
        else:
            self.hero_level = hero_level
        #
        self.current_victories = current_victories if current_victories is not None else 0
        #


        if encounter_difficulty.upper() not in list(EncounterVictoriesbyDifficulty._member_map_.keys()):
            raise ValueError(f"encounter_difficulty must be one of {list(EncounterVictoriesbyDifficulty._member_map_.keys())}.")
        else:
            self.encounter_difficulty = encounter_difficulty

        match self.encounter_difficulty.upper():
            case 'TRIVIAL':
                encounter_budget_low = 0
                encounter_budget_high = Encounter.df_encounter_strength.at[hero_level, hero_count-1]
                self.encounter_budget = "<"+str(encounter_budget_high)
                
            case 'EASY':
                encounter_budget_low = Encounter.df_encounter_strength.at[hero_level, hero_count-1]
                encounter_budget_high = Encounter.df_encounter_strength.at[hero_level, hero_count]
                self.encounter_budget = ">="+str(encounter_budget_low) + ", <" + str(encounter_budget_high)

            case 'STANDARD':
                encounter_budget_low = Encounter.df_encounter_strength.at[hero_level, hero_count]
                encounter_budget_high = Encounter.df_encounter_strength.at[hero_level, hero_count+1]
                self.encounter_budget = ">="+str(encounter_budget_low) + ", <" + str(encounter_budget_high)

            case 'HARD':
                encounter_budget_low = Encounter.df_encounter_strength.at[hero_level, hero_count+1]
                encounter_budget_high = Encounter.df_encounter_strength.at[hero_level, hero_count+3]
                self.encounter_budget = ">="+str(encounter_budget_low) + ", <" + str(encounter_budget_high)

            case 'EXTREME':
                encounter_budget_high = Encounter.df_encounter_strength.at[hero_level, hero_count+3]
                self.encounter_budget = ">="+str(encounter_budget_high)
        
        if self.current_victories > 5:
            self.general_creature_level_cap = hero_level+3
        else:
            self.general_creature_level_cap = hero_level+2

        self.solo_creature_cap = hero_level+1
        self.minion_squads = 0 if random.choice(range(1,10)) < 5 else random.choice(range(2,4))
        self.initiative_groups = Encounter.df_encounter_strength.at[hero_level,1]
        
    
# %%

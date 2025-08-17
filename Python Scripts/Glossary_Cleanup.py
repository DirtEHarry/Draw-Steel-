import re
# %%
glossary =  """- **Ability**: Special main actions, maneuvers, and more that a creature can use to affect other creatures, objects, and the environment. p. 69
- **Ability Roll**: A power roll made as part of using an ability. Skills can’t be applied to ability rolls. p. 73
- **Adjacent**: Within 1 square. p. 76
- **Advance Move Action**: A main action that allows a creature to move a number of squares up to their speed. This movement can be broken up by a creature’s maneuver and main action. p. 272
- **Agility**: A characteristic that represents a creature’s coordination and nimbleness. p. 3
- **Aid Attack Maneuver**: A maneuver that allows a creature to choose an enemy adjacent to them. The next ability roll an ally makes against that enemy before the start of the aiding creature’s next turn gains an edge. p. 273
- **Ally**: A creature who is willingly friendly to another creature. p. 73
- **Ancestry**: A humanoid creature’s species. Every hero has an ancestry. p. 21
- **Area of Effect**: The squares affected by an ability that creates an aura, burst, cube, line, or wall. (An ability that creates an area of effect affects targets simply by those targets being in its area, as opposed to a strike.) p. 71
- **Argument**: A plea the heroes make during a negotiation to convince one or more NPCs to work with them. p. 287
- **Artifact**: A powerful treasure that can unbalance the game. p. 336
- **Artisan**: A follower who undertakes crafting projects for a hero. p. 350
- **Aura**: When an ability or other effect creates an aura, that area is expressed as “X aura.” The number X is the radius of the aura, which always originates from the creature or object who created it, extends from the outside of the creator’s space, and moves with them. p. 71
- **Background**: A hero’s culture and career. p. 53
- **Bane**: A situational disadvantage that gives a creature a −2 penalty to a power roll. p. 5
- **Bleeding**: A condition that causes a creature to take 1d6 + level dam- **age whenever they use a main action or triggered action, or make a power roll using Might or Agility. p. 77
- Bonus**: A positive number that increases a creature’s statistics or the roll of a die. p. 5
- **Breakthrough**: A natural 19 or 20 on a project roll. When a character experiences a breakthrough, they can make another project roll for the same project as part of the same respite activity. p. 293
- **Burrow**: A movement mode available to creatures with “burrow” in their speed entry, or who gain the capability to temporarily burrow. Such creatures can move through dirt horizontally at full speed. p. 268
- **Burst**: When an ability or other effect creates a burst, that area is expressed as “X burst.” The number X is the radius of the burst, which always originates from the creature or object who created it, extends from the outside of the creator’s space, and lasts only for as long as it takes to affect its targets. p. 71
- **Capital**: The largest city in Orden, filled with art, culture, and intrigue. p. 11
- **Career**: The job a hero had before becoming a hero. p. 58
- **Catch Breath Maneuver**: A maneuver that allows a hero to spend a Recovery and regain Stamina equal to their recovery value. p. 273
- **Censor**: A class for a hero who is a trained warrior devoted to a saint or god. p. 78
- **Characteristics**: Statistics used to represent a creature’s mental and physical prowess, broken out as Might, Agility, Reason, Intuition, and Presence. Each characteristic has a score that ranges from −5 to +5. p. 3
- **Charge Main Action**: A main action that allows a creature to move up to their speed in a straight line, then make a melee free strike or use an ability with the Charge keyword against a target when they end their move. p. 274
- **Ceiling**: Any solid surface above a creature. p. 76
- **Clarity**: The talent’s Heroic Resource. Unlike other Heroic Resources, clarity can go below 0, leaving a talent strained. p. 187
- **Class**: A hero’s current role, which largely determines how they interact with the game’s rules. p. 69
- **Claw Dirt**: An ability that uses a maneuver to allow a creature without “burrow” in their speed entry to burrow. p. 268
- **Climb**: A movement mode that allows a creature to climb without using additional squares of movement. A creature without “climb” in their speed entry or the temporary ability to climb must use 2 squares of movement to climb 1 square. p. 269
- **Combat Round**: A segment of a combat encounter in which each crea- **ture participating in the battle takes a turn. p. 265
- Complication**: A dramatic narrative twist that deepens a hero’s backsto- **ry and gives them a rules benefit and drawback. Complications are an optional rule. p. 233
- Concealment**: A state where a target has their form entirely covered in a concealing effect that doesn’t block line of effect, such as darkness or fog. While a target has concealment, strikes used against them take a bane. p. 276
- **Condition**: A negative effect that applies to a creature and uses a uni- **versal shorthand name. Bleeding, dazed, frightened, grabbed, prone, restrained, slowed, taunted, and weakened are conditions in Draw Steel. p. 77
- Conduit**: A class for a hero who is the devoted spellcasting priest of a saint or god. p. 94
- **Consequence**: An impactful setback suffered by a creature when they make a test. A consequence can occur whether or not the creature making the test succeeds or fails. p. 250
- **Introduction xi Consumable**: A treasure that can be used a limited number of times before it is expended. p. 314
- **Cover**: A state where a target has at least half their form, but not all their form, blocked by a solid obstruction. While a target has cover, damage-dealing abilities used against them take a bane. p. 276
- **Crafting Project**: A downtime project undertaken to create a treasure, a vehicle, or some other object. p. 295
- **Crawl**: A movement mode that allows a prone creature to move. A prone creature must use 2 squares of movement to crawl 1 square. p. 269
- **Creature**: Living and unliving beings, including constructs and undead. p. 6
- **Critical Hit**: When a creature rolls a natural 19 or 20 on an ability roll made as part of a main action, that creature gains an additional main action that they can use immediately. An ability roll made as part of a maneuver can’t score a critical hit. p. 75
- **Cube**: When an ability or other effect creates a cube, that area is expressed as “X cube.” The number X is the length of each of the area’s sides. A cube effect might last only as long as it takes to affect its targets, or it might have a duration specified by the effect. p. 71
- **Culture**: The community in which a hero was raised. p. 53
- **d3**: A three-sided die, often rolled using a d6. p. 4
- **d6**: A six-sided die. p. 4
- **d10**: A ten-sided die. p. 4
- **d100**: A hundred-sided die, usually rolled using two d10s. p. 4
- **Damage**: A harmful effect that reduces the Stamina of a creature or object. p. 277
- **Damage Immunity**: A trait that allows a target to reduce damage they take of a specific damage type. Damage immunity is expressed as “[damage type] immunity X,” or “damage immunity X” to represent im- **munity to all damage. Damage of the specified type dealt to the target is reduced by X. p. 277
- Damage Type**: A classification often given to elemental and supernatural damage sources. Acid, cold, corruption, fire, holy, light- **ning, poison, psychic, and sonic are damage types in Draw Steel. p. 277
- Damage Weakness**: A trait that makes a target increase damage they take of a specific damage type. Damage weakness is expressed as “[damage type] weakness X,” or “damage weakness X” to represent weakness to all damage. Damage of the specified type dealt to the target is increased by X. p. 277
- **Damaging Terrain**: An area of obstacles that deal damage to creatures who are in the area or move through it. A creature can’t shift into or out of damaging terrain, and can’t jump out of damaging terrain. p. 270
- **Dazed**: A condition that limits a creature to doing only one thing on their turn: use a main action, use a maneuver, or use a move action. A dazed creature also can’t use triggered actions, free triggered actions, or free maneuvers. p. 77
- **Defend Main Action**: A main action that allows a creature to impose a double bane on all ability rolls made against them until the start of their next turn. Additionally, the creature has a double edge on tests when called for to resist environmental effects or a creature’s traits or abilities. p. 274
- **Devil**: An ancestry from the Seven Cities of Hell. p. 26
- **Difficult Terrain**: An area of obstacles that are difficult to move through. It costs 1 additional square of movement to enter a square of difficult terrain. A creature can’t shift into or out of difficult terrain, and can’t jump out of difficult terrain. p. 270
- **Dig Maneuver**: A maneuver that allows a creature with “burrow” in their speed entry or the temporary ability to burrow to move a number of squares equal to their size vertically through dirt. p. 268
- **Director**: The player who prepares, presents, and adjudicates the game for all the other players, who each create and run a hero. p. 3
- **Discipline**: The null’s Heroic Resource. p. 147
- **Disengage Move Action**: A move action that allows a creature to shift 1 square. p. 272
- **Distance**: The number of squares away that a creature using an ability can affect targets with that ability. The “Distance” entry in an area abili- **ty also includes the type of area of effect created by that ability. p. 71
- Double Bane**: When a creature has two or more banes and no edges applied to a power roll , they have a double bane on the roll. A double bane applies no penalty to a power roll, but instead automatically decreases the tier outcome of the roll by one tier. p. 5
- **Double Edge**: When a creature has two or more edges and no banes applied to a power roll l, they have a double edge on the roll. A double edge adds no bonus to a power roll, but instead automatically increases the tier outcome of the roll by one tier. p. 5
- **Downtime Project**: A task a hero undertakes during one or more respites. p. 293
- **Dragon Knight**: An ancestry with a draconic heritage. p. 28
- **Drama**: The troubadour’s Heroic Resource. p. 203
- **Dwarf**: An ancestry with stone skin and short stature. p. 30
- **Dying**: A state a hero enters when their Stamina is 0 or lower but doesn’t reach the negative of their winded value. While dying, a hero is bleeding and they can’t use the Catch Breath maneuver in combat. A hero dies when their Stamina equals the negative of their winded value. p. 278
- **Echelon**: A grouping of heroic levels that informs players of the types of heroic deeds the heroes can achieve. There are four echelons of play: 1st echelon (1st to 3rd level), 2nd echelon (4th to 6th level), 3rd echelon (7th to 9th level), and 4th echelon (10th level). p. 8
- **Edge**: A situational advantage that grants a creature a +2 bonus to a power roll. p. 5
- **Elementalist**: A class for a hero mage who wields the elemental forces of the timescape—earth, green, fire, the void, and more. p. 112
- **EoT**: An abbreviation used in an ability tier outcome for an effect that lasts until the end of the affected creature’s next turn. p. 76
- **Enemy**: A creature who is hostile to another creature. p. 73
- **Enhancement**: A property given to an armor, implement, or weapon treasure that a hero creates as part of a crafting project. p. 296
- **Escape Grab Maneuver**: A maneuver that allows a grabbed creature to make an ability roll to escape. p. 273
- **Essence**: The elementalist’s Heroic Resource. p. 113
- **Experience (XP)**: A hero’s Victories convert to Experience when they finish a respite. Experience permanently increases a hero’s capabilities by allowing them to increase in level. p. 7
- **Draw Steelxii Falling**: When a creature falls 2 or more squares, they take 2 damage for each square they fall (to a maximum of 50 damage) and land prone. A falling creature can reduce the effective height of their fall by a num- **ber of squares equal to their Agility score (minimum 0). p. 269
- Ferocity**: The fury’s Heroic Resource. p. 131
- **Flanking**: When two or more allied creatures are adjacent to and on opposite sides of an enemy, those creatures are flanking that enemy. A creature flanking an enemy gains an edge on melee strikes against that enemy. p. 276
- **Fly**: A movement mode available to creatures with “fly” in their speed entry, or who gain the capability to temporarily fly. Such creatures can move through the air horizontally or diagonally at full speed and remain in midair. If a flying creature is made prone or has their speed reduced to 0, they fall. p. 269
- **Focus**: The tactician’s Heroic Resource. p. 175
- **Forced Movement**: When an ability or effect compels a creature to move, usually against their will. There are three types of forced move- **ment**: a pull, a push, and a slide. Forced movement is always along the ground unless noted as vertical. Forced movement can be reduced by stability. p. 270
- **Follower**: An NPC dedicated to helping a hero. Many of the actions of a follower are controlled by a player. p. 350
- **Free Maneuver**: A maneuver that doesn’t count against the one maneuver per turn a creature can take. A free maneuver can only be used by a creature on their turn. p. 267
- **Free Strike**: The simplest and most basic weapon attack any creature can make. A free strike is most often used on another creature’s turn, when a rule gives a creature not taking their turn an opportunity to make a quick hit against a foe. A creature can also make a free strike as a main action, but it’s not the best bang for buck. p. 275
- **Free Triggered Action**: An action a creature can use on any turn, including their own, but only when a specific trigger occurs. There is no limit to the number of free triggered actions a creature can take during combat. p. 267
- **Frightened**: A condition that causes a creature to take a bane on ability rolls against the source of their fear. The creature can’t willingly move closer to the source of their fear, and that source gains an edge on ability rolls made against the creature. p. 77
- **Fury**: A class for a hero warrior who courses with the ferocity of the Primordial Chaos. p. 130
- **God**: A deity who grants power to their most devout worshipers through saint intermediaries. p. 353
- **Grab Maneuver**: A maneuver that allows a creature to make an ability roll to make another creature grabbed by them. p. 273
- **Grabbed**: A condition that reduces a creature’s speed to 0 and causes them to take a bane on abilities that don’t target the creature, object, or effect that has them grabbed. p. 77
- **Ground**: Any surface a creature could typically stand, sit, or lie upon. p. 76
- **Group Test**: Two or more creatures attempting to overcome a single, simple task together can make a group test. If half or more of the creatures succeed on their individual test, the group test succeeds. Otherwise the group test fails. p. 260
- **Guide**: A manual that gives a downtime project a specific number of project points without requiring a project roll. p. 294
- **Hakaan**: An ancestry with stone giant blood. p. 36
- **Heal Main Action**: A main action that allows a creature to target an adjacent creature to make them feel better. The target can spend a Recovery to regain Stamina, or can make a saving throw against one effect. p. 274
- **Hero**: A player character, created and run by a player other than the Director. p. 15
- **Heroic Ability**: An ability used by a hero that costs a Heroic Resource to activate. p. 70 ^72b7e3
- **Hero Tokens**: A group resource that is shared by all heroes, and which can be spent to gain surges, succeed on saving throws, reroll tests, or regain Stamina. p. 5
- **Heroic Resource**: A measure of a hero's combat power that increases during battle, and which can be spent to use abilities or improve their effectiveness. p. 7
- **Hide Maneuver**: A maneuver that allows a creature to hide from other creatures who aren’t observing them. p. 273
- **High Elves**: A fey ancestry in tune with innate magic that affects how others interact with them. p. 34
- **High Ground**: A creature has the advantage of high ground when they use an ability against a target while standing on the ground and occupying a space that is fully above the target’s space. This advantage grants the creature an edge on the ability roll. p. 270
- **Hover**: A creature who has “hover” in their speed entry (commonly alongside “fly” or “teleport”), or who gains the ability to temporarily hover, can remain motionless in midair. They don’t fall even if they are knocked prone or their speed is reduced to 0. p. 269
- **Human**: An ancestry much like humans in the real world, except that they can sense magic. p. 38
- **Humanoid**: Creatures who are of similar size to, have similar limb arrangements as, and have sapience on par with humans. p. 21
- **Implement**: A piece of jewelry, a staff, an orb, a wand, or some other object used by a creature to channel supernatural power. p. 299
- **Insight**: The shadow’s Heroic Resource. p. 161
- **Interest**: A negotiation statistic that determines how interested an NPC is in helping out the heroes. p. 284
- **Intuition**: A characteristic that represents a creature’s instincts and experience. p. 3
- **Item Prerequisite**: Raw materials, a foundational object, or some other item that must be obtained before a downtime project can be started. p. 293
- **Jump**: A creature can automatically long jump a number of squares up to their Might or Agility score (their choice). The height of their jump is automatically 1 square as part of that movement. A creature who wants to jump farther or higher must make a Might or Agility test. p. 269
- **Kit**: A fighting style that comes with equipment to match. Kits are available to most heroes who wield weapons and wear armor. p. 217
- **Knockback Maneuver**: A maneuver that allows a creature to push away an adjacent creature. p. 273
- **Level**: A measure of a hero’s, creature’s, or effect’s overall power. The higher the level, the more powerful the hero, creature, or effect. Level 1 is the lowest level in Draw Steel, and level 10 is the highest. p. 18
- **Leveled Treasure**: A treasure that can be used at will, and which increases in power as its hero wielder gains new levels. p. 327
- **Line**: When an ability or other effect creates a line, that area is expressed as “A × B line.” The number A denotes the line’s length in squares, while the number B equals the line’s width and height in squares. When you create a line area of effect, the squares in that area must be in a straight line. A line effect might last only as long as it takes to affect its targets, or it might have a duration specified by the effect. p. 71
- **Line of Effect**: To target a creature or object with an ability or other effect, a creature must have line of effect to that target. If any solid object, such as a wall or pillar, completely blocks the target from the creature, then the creature doesn’t have line of effect. p. 76
- **Main Action**: An activity used to accomplish the most impactful endeavors a creature can accomplish during combat. A creature can also use their main action to use a maneuver or move action instead. p. 274
- **Malice**: A combat resource the Director can spend to activate specific monster features. See Draw Steel: Monsters Maneuver: An activity that requires less focus and exertion during combat than a main action. p. 273
- **Manifold**: A world or plane of existence. p. 12
- **Melee**: Melee abilities require a creature to make contact with a target using the creature’s body, a weapon, or an implement. p. 71
- **Melee Free Strike**: A free strike made using a melee ability. p. 275
- **Memonek**: An ancestry of machine people. p. 40
- **Might**: A characteristic that represents a creature’s strength and brawn. p. 3
- **Montage Test**: Heroes making a series of different tests that represent them working together over time to accomplish a common goal. p. 261
- **Motivation**: A negotiation trait an NPC has that determines what type of arguments could more easily sway them. p. 284
- **Mounted Combat**: Special rules that apply when one creature rides another into battle. p. 279
- **Move Action**: An activity that allows a creature to move around the battlefield. p. 272
- **Movement**: The act of moving on an encounter map, measured in squares. p. 267
- **Mundane**: Used to describe an ability, creature, object, or effect that isn’t magic or psionic. The opposite of supernatural. p. 6
- **Natural 19 or 20**: When the result of a power roll is 19 or 20 before adding any modifiers. A natural 19 or 20 always achieves a tier 3 outcome on a power roll. On an ability roll with an ability that uses a main action, it is also a critical hit. p. 5
- **Natural Roll**: The result of a power roll before adding any modifiers. p. 5
- **Negotiation**: A social interaction encounter where the heroes attempt to make a deal with an NPC. p. 283
- **No Action**: Denoting a very simple activity that can be done anytime during combat, and generally without limit. A creature can undertake “no action” activities even when it isn’t their turn. p. 267
- **NPC**: A nonplayer character, usually created and run by the Director. p. 6
- **Null**: A class for a hero who is an unarmed psionic warrior with the ability to dampen supernatural effects. p. 146
- **Object**: Inanimate matter, including walls, rocks, vehicles, and corpses (the kind that can’t move around and bite you), as well as living non-creatures such as plants. p. 6
- **Objective**: A goal the heroes have during a combat encounter that must be achieved to end an encounter victoriously. p. 279
- **Opportunity Attack**: When an adjacent enemy willingly moves away from a creature without shifting or teleporting, the creature can make a melee free strike as an opportunity attack against the enemy. p. 275
- **Opposed Power Roll**: Two creatures with opposed goals each make a test to see who wins out. The test totals are compared, and the higher total succeeds while the lower fails. p. 253
- **Orc**: An ancestry of people with magic blood in their glowing veins. p. 42
- **Orden**: The prime manifold, where humans, elves, dwarves, and orcs share a world with dragons, goblins, kobolds, and dozens of other speaking peoples. p. 10
- **Patience**: A negotiation statistic that determines how much time and effort an NPC is willing to expend listening to and arguing with the heroes. p. 284
- **Penalty**: A negative number that decreases a creature’s statistics or the roll of a die. p. 5
- **Perk**: A feature available to all heroes that helps with exploration, investigation, negotiation, and more. p. 227
- **Piety**: The conduit’s Heroic Resource. p. 95
- **Pitfall**: A negotiation trait an NPC has that determines what type of arguments will not work on them. p. 284
- **Polder**: An ancestry of short folk who can slip into shadows to hide. p. 44
- **Potency**: A value that determines if a target has a characteristic low enough to be affected by an effect. p. 74
- **Power Roll**: A roll of 2d10 plus a characteristic score that has three different possible tier outcomes—tier 1, tier 2, or tier 3. A power roll can be an ability roll or a test. p. 4
- **Presence**: A characteristic that represents a creature’s force of personality. p. 3
- **Project Event**: An event that can occur when a hero undertakes a project roll for a downtime project. p. 294
- **Project Goal**: The number of project points that must be accrued to complete a downtime project, providing a rough representation of the effort required to complete the project. p. 293
- **Project Points**: Points earned by a hero toward a project goal. p. 293
- **Project Roll**: A special test a hero makes while working on a downtime project during a respite. A project roll doesn’t have any tier outcome. Instead, its total is earned as project points toward completing the project. p. 293
- **Project Source**: Lore that must be obtained before a downtime project can be started. p. 293
- **Prone**: A condition that causes a creature to become flat on the ground. Strikes made by a prone creature take a bane, and melee abilities used against a prone creature gain an edge. p. 77
- **Pull**: A form of forced moved that pulls a target toward a creature or effect, moving them in a horizontal straight line. p. 270
- **Push**: A form of forced moved that pushes a target away from a creature or effect, moving them in a horizontal straight line. p. 270
- **Ranged**: Ranged abilities can be used to target creatures or objects too far away to make direct contact with. p. 71
- **Ranged Free Strike**: A free strike made using a ranged ability. p. 275
- **Reactive Test**: When the Director asks for a test without context to see if a hero can react to an event or effect they are unaware of. p. 253
- **Reason**: A characteristic that represents a creature’s logical mind and education. p. 3
- **Recoveries**: A limited healing resource that all heroes have, allowing them to regain Stamina lost to damage. p. 7 ^578de5
- **Recovery Value**: The amount of Stamina a hero regains when they spend a Recovery, equal to one-third of their Stamina maximum. p. 7
- **Renown**: A measure of a hero’s fame. p. 350
- **Research Project**: A downtime project undertaken to discover lore or learn something new. p. 303
- **Respite**: A 24-hour period of focused rest that allows heroes to regain Stamina and Recoveries, and to work on downtime projects. p. 7
- **Respite Activity**: An activity that can be undertaken during a respite. A hero can take one respite activity per respite. p. 7
- **Restrained**: A condition that reduces a creature’s speed to 0 and pre- **vents them from using the Stand Up maneuver or being forced moved. p. 77
- Retainer**: A follower who adventures alongside a hero. p. 350
- **Revenant**: An undead ancestry. Revenants return to the mortal world to complete unfinished business they had in life. p. 46
- **Reward**: A helpful boon granted by succeeding on a test, gained in addition to the creature making the test accomplishing what they set out to do. A creature always gains a reward on a test that is a natural 19 or 20. p. 313
- **Ride Move Action**: A move action that allows a rider on a mount to move the mount up to the mount’s speed, taking the rider with them. p. 272
- **Rolled Damage**: Variable damage determined by the outcome of an ability roll. Effects that grant bonuses to rolled damage have no effect on damage that is dealt without an ability roll. p. 74
- **Sage**: A follower who undertakes research projects for a hero. p. 350
- **Saint**: A legendary disciple of a god who can grant divine power to creatures who venerate them. p. 353
- **Save Ends**: An effect noted as “(save ends)” lasts until the creature affected by it succeeds on a saving throw, or until a combat encounter ends. p. 76
- **Saving Throw**: A creature makes a saving throw to end a “save ends” effect at the end of their turn. They roll a d10, and if the roll is 6 or higher, the effect ends. p. 76
- **Search for Hidden Creatures Maneuver**: A maneuver that allows a creature to make a test to locate nearby creatures who are hidden from them. p. 259
- **Shadow**: A class for a hero who is an expert infiltrator and thief utilizing magic. p. 160
- **Shift**: A movement mode that doesn’t provoke opportunity attacks. Whenever a rule allows a creature to shift, they can choose to make a regular move of the same number of squares instead. p. 268
- **Side**: A group of creatures working together in a combat encounter. p. 265
- **Signature Ability**: An ability a character can use without spending a Heroic Resource, or that a monster can use without the Director spending Malice. p. 70
- **Size**: An indication of a creature’s space and their overall weight and height relative to other creatures. p. 265
- **Skill**: Special knowledge or training that can be applied to a test. When a skill applies to a test, it grants a +2 bonus to the power roll. p. 254
- **Slide**: A form of forced moved that slides a target in any direction, moving them along any horizontal line. p. 270
- **Slowed**: A condition that reduces a creature’s speed to 2. p. 77
- **Space**: The number of squares taken up by a creature or object in length, width, and height, and the area of the same size that a creature or object occupies on an encounter map. p. 265
- **Speed**: A measure of how many squares a creature can move when taking the Advance move action during combat. p. 267
- **Square**: The smallest unit of measurement on an encounter map. Distance, space, and speed are all reckoned in squares. p. 265
- **Stability**: A measure of a creature’s immovability. When a creature is forced moved, the distance they can be force moved is reduced by a number of squares equal to their stability. p. 272
- **Stamina**: A measure of a creature’s health and vitality. When a hero's Stamina is reduced to 0 or lower, they are dying. When a nonhero creature’s Stamina is reduced to 0, they die or are knocked unconscious, as determined by the creature who reduced them to 0 Stamina. p. 277
- **Stand Up Maneuver**: A maneuver that a prone creature can use to end the prone condition on themself. Alternatively, a creature can use this maneuver on a willing adjacent prone creature to end the prone condition on them. p. 274
- **Strained**: A state the talent enters when they have clarity below 0, and which effects their abilities. p. 187
- **Strike**: An ability that deals damage to or imposes an effect on specific chosen targets. (A strike is different this way than an ability that produces an area of effect.) p. 70
- **Subclass**: A choice each hero makes at 1st level that determines a specialization within their class. p. 69
- **Suffocating**: A state that a creature who needs to breathe suffers if they aren’t able to breathe. p. 278
- **Supernatural**: Used to describe an ability, creature, object, or effect that is magic or psionic in nature. p. 6
- **Surge**: A universal benefit any hero can gain and spend to deal extra damage with an ability or to increase an ability’s potency. p. 75
- **Surprised**: A creature who is surprised can’t take triggered actions or free triggered actions, and ability rolls against them gain an edge. p. 266
- **Swim**: A movement mode that allows a creature to swim without using additional squares of movement. A creature without “swim” in their speed entry or the temporary ability to swim must use 2 squares of movement to swim 1 square. p. 269
- **Tactician**: A class for a hero who is a brilliant strategist and weapons expert. p. 174
- **Talent**: A class for a hero who is a master of psionics. p. 186
- **Taunted**: A condition that causes a creature to have a double bane on ability rolls that don’t target the creature or effect that taunted them. p. 77
- **Target**: A creature or object affected by an ability or other effect. The target of an enemy’s ability typically takes damage, has a condition or harmful effect imposed on them, or both. The target of an ally’s ability typically gains some beneficial effect. p. 73
- **Teleport**: Moving from one location to another instantaneously. Teleporting requires line of effect to the space where a creature ends up, bypasses obstacles, and doesn’t provoke opportunity attacks or other effects triggered by moving. p. 269
- **Temporary Stamina**: An additional pool of Stamina that decreases first when a creature takes damage, and which disappears at the end of an encounter if not already lost. p. 278
- **Test**: A power roll made by a creature to affect or interact with the world around them that doesn’t use an ability. Skills can be applied to tests. p. 249
- **Tier Outcome**: The three possible effects for a power roll, based on the total of the power roll. p. 4
- **Tier 1**: The worst tier outcome of a power roll, achieved when the total of the roll is 11 or lower. p. 4
- **Tier 2**: The second-worst tier outcome of a power roll, achieved when the total of the roll is between 12 and 16. p. 4
- **Tier 3**: The best tier outcome of a power roll (other than a critical hit), achieved when the total of the roll is 17 or higher. p. 4
- **Title**: A special reward that a hero can earn while adventuring, and which grants benefits or new abilities. p. 338
- **Time Raider**: An ancestry of four-armed psionic folk with ocular sensors instead of eyes. p. 48
- **Timescape**: A multiverse of worlds, also know as manifolds, connected by the Sea of Stars. p. 12
- **Treasure**: A piece of supernatural equipment, from weapons and armor to implements and more. p. 313
- **Triggered Action**: An action a creature can use on any turn, including their own, but only when a specific trigger occurs. Each creature can use one triggered action per round. p. 267
- **Trinket**: A treasure that can be used at will without any reduction in its power. p. 321
- **Troubadour**: A class for a hero who is a storytelling swashbuckler.
- **Turn**: A creature’s turn in combat consists of a main action, a maneuver, and a move action. p. 267
- **Unattended Object**: An object that isn’t worn, held, or controlled by a creature. p. 6
- **Underwater combat**: Special rules that apply when creatures fight beneath the sea, in rivers or pools, in underwater lairs, and similar areas. p. 278
- **Untyped Damage**: Damage dealt by an ability or other effect that has no damage type associated with it. p. 277
- **Vasloria**: A forested, feudal-medieval continent in Orden. p. 10
- **Vertical**: When any form of forced moved is noted as vertical, the creature performing the forced movement can move the target up or down (though not into the ground) in addition to horizontally. p. 271
- **Victories**: A measure of a hero's increasing power over the course of an adventure, earned by triumphing in battles and overcoming other challenges. p. 7
- **Walk**: The most common movement type, used to move over solid ground. Walking can incorporate ambulating on legs, rolling, slithering, or any other default method of movement. p. 268
- **Wall**: When an ability or other effect creates a wall, that area is expressed as “X wall.” The number X is how many squares are used to make the wall. Each square must share at least one side (not just a corner) with another square of the wall. A wall effect has a duration specified by the effect, or it lasts indefinitely or until destroyed. p. 71
- **Weakened**: A condition that causes a creature to take a bane on power rolls. p. 77
- **Wealth**: A measure of a hero's material worth. p. 351
- **Winded**: A state a creature enters when their Stamina is equal to or less than their winded value (half their Stamina maximum). p. 278
- **Wode Elf**: A fey ancestry in tune with magical forests. p. 32
- **Wrath**: The censor’s Heroic Resource. p. 79"""

# Removes instances where "- **" is followed by [a-z]
glossary = re.sub(r"-\s\*\*(?=[a-z])", "", glossary)

# Replaces instances where "- " is followed by [A-Z] with "- **[A-Z]"
glossary = re.sub(r"-\s(?=[A-Z])", "- **", glossary)




text_list_split = []
item_list = glossary.split('- ')
item_list.remove('')

for glossary_item in item_list:
    try:
        dict_key = glossary_item.split('**: ')[0]
        dict_key = re.sub(r"\*\*",'# ', dict_key)
    except:
        raise IndexError(f"{glossary_item.split('**: ')[0]} caused the exception.")
    
    dict_value = glossary_item.split('**: ')[1]
    dict_value = dict_value.replace('\r\n','')

    text_list_split.append([dict_key, dict_value])

output_list = []
for item in text_list_split:
    result = "\n".join(line.strip() for line in item)
    output_list.append(result)
    print(result)

    
# %%

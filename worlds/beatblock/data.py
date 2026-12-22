game_name = "Beatblockapelago"

origin_region = "game"

# Level names are case sensitive
GAME = {
    "Intro" : [
        "Tutorial", #You start with this anyways because the game demands it
        "Shinamon no Neko",
        "Move Right Along!",
        "so stressed!",
        "Rhythmic Shield",
    ],
    "Mines" : [
        "Through the Static",
        "Gritted Strings",
        "BLOW A FUSE",
        "Femme Fatale",
        "Take A Number (Polished Gem Mix)",
    ],
    "Bounces" : [
        "Night Echo (Future Funk Mix)",
        "Ladybug Castle",
        "Cache",
        "BEATROCK (get it?)",
        "VESSEL COMPLEX (ft. Micah Callari)"
    ],
    "Inverses" : [
        "Cobblestone Counterpoint",
        "Island of Orchids",
        "selfportrait",
        "UNDO UNDO",
        "ILOVEYOU.vbs",
    ],
    "Sides" : [
        "publico cautivo",
        "3-Bit Bebop",
        "AU CONTRAIRE",
        "Triplet Test",
        "Destroy, Destroy (ft. eili)",
    ],
    "Fusion" : [
        "Lawrence",
        "Heated Battle! ~ Disco Bakery",
        "C-me B-me",
        "Omelette Cafe By Road 38",
        "cloud factory",
        "Fragmented Existence",
        ":))))",
        "lonely (ft. sofuu)"
    ],
    "Master" : [
        "DAMOCLISM",
        "+ERABY+E CONNEC+10N",
        "NISENEN",
        "Novena",
        "what's a keygen?", # THIS IS LOWERCASE BECAUSE STOOPID
        "Era Chimaera",
    ],
    "Collab" : [
        "Code Remix",
        "Lucky Break",
        "Empty Diary",
        "Spin Cycle",
        "heptagramme",
        "Recollection (ft. Risa Kodaka)",
        "Drops"
    ],

    # The starcount ones
    "Extra" : [
        "real",
        "i forgot the title at home",
        "LET HIM COOK !!!",
        "NEURON SPLITTER"
    ]
    # You're not allowed to tanget becasue we are EVIL
    # "Freeplay" : [
    #     "gone fishin'"
    # ]
}

# only used for looking up the victory level :sob:
inversed_game = {
    level: atom
    for atom in GAME.keys()
    for level in GAME[atom]
}

# Ill get some input becasue some feel like they should have a warning but the game doesnt explicitly tell you
# seizure_warning = []
# explicit_warning = []

# Exclude tutorial
levels_list = [
    level
    for atom_levels in GAME.values()
    for level in atom_levels
    if level != "Tutorial"
]

atom_list = list(GAME.keys())

# Marathons
# Sad that im too stupid to automate the levels and atoms
marathons = {
    "Back to Basics": {
        "atoms": [
            "Intro",
            "Mines",
            "Sides",
            "Bounces",
            "Inverses"
        ],
        "levels": [
            "Tutorial",
            "Through the Static",
            "publico cautivo",
            "Night Echo (Future Funk Mix)",
            "Cobblestone Counterpoint"
        ]
    },
    "Boss Rush!": {
        "atoms": [
            "Intro",
            "Sides",
            "Inverses",
            "Bounces",
            "Mines",
            "Master"
        ],
        "levels": [
            "Rhythmic Shield",
            "Destroy, Destroy (ft. eili)",
            "ILOVEYOU.vbs",
            "BEATROCK (get it?)",
            "BLOW A FUSE",
            "Novena"
        ]
    },
    "The Demo Disc": {
        "atoms": [
            "Mines",
            "Intro",
            "Sides",
            "Collab",
            "Inverses",
            "Fusion",
            "Master"
        ],
        "levels": [
            "Gritted Strings",
            "so stressed!",
            "publico cautivo",
            "Code Remix",
            "ILOVEYOU.vbs",
            "Lawrence",
            "+ERABY+E CONNEC+10N"
        ]
    },

    # Per atom
    "Introduction Insanity": {
        "atoms": ["Intro"],
        "levels": GAME["Intro"]
    },
    "Mines Monarch": {
        "atoms": ["Mines"],
        "levels": GAME["Mines"]
    },
    "Bounce Bonanza": {
        "atoms": ["Bounces"],
        "levels": GAME["Bounces"]
    },
    "Inverse Industries": {
        "atoms": ["Inverses"],
        "levels": GAME["Inverses"]
    },
    "Sides Synergy": {
        "atoms": ["Sides"],
        "levels": GAME["Sides"]
    },
    "Fusion Frenzy": {
        "atoms": ["Fusion"],
        "levels": GAME["Fusion"]
    },
    "Master Mystery": {
        "atoms": ["Master"],
        "levels": GAME["Master"]
    },
    "Collab Confluence": {
        "atoms": ["Collab"],
        "levels": GAME["Collab"]
    },
    "Eclipse Evisceration": {
        "atoms": ["Extra"],
        "levels": GAME["Extra"]
    },

    # Mercy... please
    "Cranky's Celebrations": {
        "atoms": atom_list,
        "levels": levels_list
    }
}

marathon_list =  list(marathons.keys())

tangent_list = [
    {"level": "3-Bit Bebop", "atom": "Sides"},
    {"level": "Destroy, Destroy (ft. eili)", "atom": "Sides"},
    {"level": "Spin Cycle", "atom": "Collab"}
]

achivement_list = [
    "sorry",                        # 1 miss
    "not sorry",                    # 1 barely
    "perfect score",                # P rank
    "ladybug castle",               # Stupid lazybug
    "awesome beats blocked quick",  # 2x ratemod
    "comedy area",                  # Any tangent
    "why should crowns worry",      # Fail damoclism
    "minefield"                     # Expert minesweeper (yay its technicaly included now)
]

costumes_list = [
	# "random",
	# "level",
	# "none",
	"tophat",
	"pirate",
	"dogears",
	"gearshift",
	"jolly",
	"jester",
	"partyhat",

	"gradcap",
	"origami",
	"catears",
	"pricetag",
	"square",

	"buckethat",
	
	"mine",
	"cowboy",
	"clownmask",
	"gelledhair",
	"antispiralglasses",
	
	"magicribbons",
	"antennae",
	"triangle",
	"horns",
	"spike",
	
	"bricks",
	"bunny",
	"mirror",
	"palette",
	"inverted",

	"huxley",
	"construction",
	"shades",
	"blob",
	"beret",
	"antique",
	
	"lawrence",
	"chefhat",
	"c-me",
	"stache",
	"bulb",
	"cloudy",
	"recording",
	"duck",
	"statuesque",
	
	"crown",
	"fedora",
	"eggy",
	"novena",
	"terminal",
	"atom",
	
	"apron",
	"dreaming",
	"retro",
	"split",
	
	"samurai",
	"2p5d",
	"ribbon",
	"heptagramme",
	"jimspim",
	"strategist",
	"heart",
	"0ssembli",
	"rfandf"
]

fish_list = [
    "blockjaw",
    "heeld",
    "puffermine",
    "hammerside",
    "inversalmon",
    "burbounce",
    "tutorbass",
    "cubelacanth",
    "catgirlfish",
    "shoppingcarp",
    "armorana",
    "staticback",
    "gritgill",
    "redfinnedrobber",
    "lyonfish",
    "blowafish",
    "allstarfish",
    "ladybug",
    "goldfish",
    "shipofship",
    "sheatrock",
    "signyfin",
    "orangeoarchid",
    "selfish",
    "sharpen",
    "suckerphish",
    "proofofperchase",
    "bebocaccio",
    "ditheredfish",
    "pianosesolphin",
    "bonesfish",
    "gearstropod",
    "deepcsmelt",
    "sunnyfish",
    "twofish",
    "microkaiju",
    "brokenfossil",
    "stringfish",
    "seaplane",
    "teradon",
    "lefisheauchocolat",
    "bottomseeder",
    "falsechimaera",
    "abracadab",
    "gillsandaspirations",
    "ibuprofin",
    "britishcrustacean",
    "codefish",
    "homerudd",
    "unbelugable",
    "turntadpole",
    "wholelobster",
    "pocketwalleye",
    "bulletheadminnow",
    "groovecroakster",
    "guitarherring",
    "beatmantaray",
    "playdart",
    "jazzy",
    "thesalmon",
    "dpsalmon",
    "caidragonhornet",
    "chiurchin",
    "bekkorse",
    "deadlysharklez",
    "fanchovy",
    "oblivateeel",
    "samvario",
    "starlitfish",
    "moploach",
    "partyrockfin",
    "stackfish",
    "tetraminnows",
    "makratfish",
    "kincrab",
    "sorasbora",
    "voiceovershark",
    "bananasquid",
    "madztom"
]

ranks_list = [
    "p",
    "s plus", "s",
    "a plus", "a",
    "b plus", "b", "b minus",
    "c plus", "c", "c minus",
    "d plus", "d", "d minus",
    "f",
]

damoclism_ranks = [
    "p",
    "s plus", "s",
    "a plus", "a",
    "f",
]

amount_of_costumes = len(costumes_list)

amount_of_fish = len(fish_list)

amount_of_levels = len(levels_list)

amount_of_ranks = len(ranks_list)
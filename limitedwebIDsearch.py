import streamlit as st

# -----------------------
# Hard-coded Items
# -----------------------
ITEMS = {
    "Wh": "AK-47 Case Hardened (Blue Gem)",
    "Wi": "AK-47 Case Hardened (Gold Gem)",
    "Zu": "AK-47 Gold Arabesque",
    "a8": "AK-47 Ice Coaled",
    "S1": "AK-47 Legion of Anubis",
    "QX": "AK-47 Wild Lotus",
    "FU": "AK-47 Fire Serpent",
    "AF": "AK-47 Hydroponic",
    "EE": "AK-47 Vulcan",
    "Ag": "AK-47 Orbit Mk01",
    "To": "M4A4 Cyber Security",
    "Xg": "M4A4 In Living Color",
    "Y9": "M4A4 Spider Lily",
    "S2": "M4A4 Tooth Fairy",
    "Ef": "M4A4 Asiimov",
    "AA": "M4A4 Howl",
    "bO": "M4A4 Temukau",
    "AE": "M4A4 Poseidon",
    "Lx": "M4A4 Neo-Noir",
    "DA": "M4A4 Evil Daimyo",
    "US": "M4A1-S Blue Phosphor",
    "aG": "M4A1-S Fizzy POP",
    "Zp": "M4A1-S Imminent Danger",
    "Tm": "M4A1-S Printstream",
    "UV": "M4A1-S Welcome to the Jungle",
    "AK": "M4A1-S Icarus Fell",
    "GH": "M4A1-S Knight",
    "AD": "M4A1-S Hot Rod",
    "Bi": "M4A1-S Mecha Industries",
    "cJ": "M4A1-S Black Lotus",
    "a7": "AWP Chromatic Aberration",
    "Zq": "AWP Desert Hydra",
    "UR": "AWP Fade",
    "aH": "AWP POP AWP",
    "ES": "AWP Asiimov",
    "GG": "AWP Dragon Lore",
    "QW": "AWP Gungnir",
    "AB": "AWP Medusa",
    "Fx": "AWP Lightning Strike",
    "Ph": "AWP The Prince",
    "Xr": "Glock-18 Clear Polymer",
    "UY": "Glock-18 Franklin",
    "ah": "Glock-18 Gamma Doppler",
    "Tn": "Glock-18 Neo-Noir",
    "Y6": "Glock-18 Snack Attack",
    "Qa": "Glock-18 Bullet Queen",
    "AL": "Glock-18 Fade",
    "D3": "Glock-18 Water Elemental",
    "Mo": "Glock-18 Warhawk",
    "bU": "Glock-18 Umbral Rabbit",
    "AH": "USP-S Orion",
    "ZE": "USP-S Black Lotus",
    "Sp": "USP-S Business Class",
    "a6": "USP-S Printstream",
    "UT": "USP-S Target Acquired",
    "Cn": "USP-S Kill Confirmed",
    "At": "USP-S Neo-Noir",
    "GM": "USP-S Royal Blue",
    "EF": "USP-S Caiman",
    "cL": "USP-S Jawbreaker",
    "Zr": "Desert Eagle Fennec Fox",
    "Y5": "Desert Eagle Ocean Drive",
    "S0": "Desert Eagle Printstream",
    "aK": "Desert Eagle Sputnik",
    "AM": "Desert Eagle Blaze",
    "FV": "Desert Eagle Golden Koi",
    "CI": "Desert Eagle Kumicho Dragon",
    "Or": "Desert Eagle Sunset Storm",
    "F9": "Desert Eagle Hypnotic",
    "Mf": "Desert Eagle Code Red",
    "TF": "P2000 Gnarled",
    "a5": "P2000 Lifted Spirits",
    "Dm": "P2000 Fire Elemental",
    "Bl": "P2000 Imperial Dragon",
    "FX": "P2000 Ocean Foam",
    "Fr": "P2000 Red FragCam",
    "L8": "P2000 Urban Hazard",
    "EC": "P2000 Ivory",
    "Cj": "P2000 Imperial",
    "Ah": "P2000 Woodsman",
    "ZC": "Five-SeveN Boost Protocol",
    "Tq": "Five-SeveN Fairy Tale",
    "a1": "Five-SeveN Scrawl",
    "Ab": "Five-SeveN Hyper Beast",
    "DM": "Five-SeveN Monkey Business",
    "Br": "Five-SeveN Violent Daimyo",
    "F0": "Five-SeveN Case Hardened",
    "Cc": "Five-SeveN Retrobution",
    "CL": "Five-SeveN Triumvirate",
    "cO": "Five-SeveN Hybrid",
    "E5": "CZ75-Auto Hexane",
    "Ba": "CZ75-Auto Imprint",
    "DO": "CZ75-Auto Pole Position",
    "Aw": "CZ75-Auto Xiangliu",
    "Xt": "CZ75-Auto Circaetus",
    "GJ": "CZ75-Auto Chalice",
    "Ov": "CZ75-Auto Emerald",
    "Fj": "CZ75-Auto Victoria",
    "Fk": "CZ75-Auto The Fuschia Is Now",
    "Ty": "CZ75-Auto Vendetta",
    "Wm": "Karambit Knife Case Hardened (Blue Gem)",
    "Wn": "Karambit Knife Case Hardened (Gold Gem)",
    "Va": "Karambit Knife Doppler (Ruby)",
    "Vb": "Karambit Knife Doppler (Sapphire)",
    "JJ": "Karambit Knife Fade",
    "JB": "Karambit Knife Marble Fade",
    "JC": "Karambit Knife Tiger Tooth",
    "I3": "Karambit Knife Lore",
    "I5": "Karambit Knife Gamma Doppler",
    "JI": "Karambit Knife Crimson Web",
    "Wq": "Butterfly Knife Case Hardened (Blue Gem)",
    "Wr": "Butterfly Knife Case Hardened (Gold Gem)",
    "WD": "Butterfly Knife Doppler (Ruby)",
    "WE": "Butterfly Knife Doppler (Sapphire)",
    "KD": "Butterfly Knife Fade",
    "KB": "Butterfly Knife Marble Fade",
    "KC": "Butterfly Knife Tiger Tooth",
    "ZR": "Butterfly Knife Lore",
    "ZW": "Butterfly Knife Gamma Doppler",
    "KF": "Butterfly Knife Crimson Web",
    "W1": "M9 Bayonet Knife Case Hardened (Blue Gem)",
    "VT": "M9 Bayonet Knife Doppler (Ruby)",
    "VU": "M9 Bayonet Knife Doppler (Sapphire)",
    "Vw": "M9 Bayonet Knife Gamma Doppler (Emerald)",
    "Jh": "M9 Bayonet Knife Fade",
    "JZ": "M9 Bayonet Knife Marble Fade",
    "Ja": "M9 Bayonet Knife Tiger Tooth",
    "JR": "M9 Bayonet Knife Lore",
    "JT": "M9 Bayonet Knife Gamma Doppler",
    "Jg": "M9 Bayonet Knife Crimson Web",
    "VM": "Bayonet Knife Doppler (Ruby)",
    "VN": "Bayonet Knife Doppler (Sapphire)",
    "Vc": "Bayonet Knife Gamma Doppler (Emerald)",
    "H9": "Bayonet Knife Fade",
    "H1": "Bayonet Knife Marble Fade",
    "H2": "Bayonet Knife Tiger Tooth",
    "Ht": "Bayonet Knife Lore",
    "Hv": "Bayonet Knife Gamma Doppler",
    "H8": "Bayonet Knife Crimson Web",
    "Hw": "Bayonet Knife Autotronic",
    "Wj": "Flip Knife Case Hardened (Blue Gem)",
    "Wk": "Flip Knife Case Hardened (Gold Gem)",
    "VF": "Flip Knife Doppler (Ruby)",
    "VG": "Flip Knife Doppler (Sapphire)",
    "Vh": "Flip Knife Gamma Doppler (Emerald)",
    "IV": "Flip Knife Fade",
    "IO": "Flip Knife Marble Fade",
    "IQ": "Flip Knife Tiger Tooth",
    "IH": "Flip Knife Lore",
    "IJ": "Flip Knife Gamma Doppler",
    "U8": "Gut Knife Doppler (Ruby)",
    "U9": "Gut Knife Doppler (Sapphire)",
    "Vm": "Gut Knife Gamma Doppler (Emerald)",
    "Iv": "Gut Knife Fade",
    "In": "Gut Knife Marble Fade",
    "Io": "Gut Knife Tiger Tooth",
    "If": "Gut Knife Lore",
    "Ih": "Gut Knife Gamma Doppler",
    "Iu": "Gut Knife Crimson Web",
    "Ii": "Gut Knife Autotronic",
    "Wo": "Huntsman Knife Case Hardened (BlueGem)",
    "Wp": "Huntsman Knife Case Hardened (Gold Gem)",
    "WR": "Huntsman Knife Doppler (Ruby)",
    "WS": "Huntsman Knife Doppler (Sapphire)",
    "Jv": "Huntsman Knife Fade",
    "Ju": "Huntsman Knife Marble Fade",
    "Jr": "Huntsman Knife Tiger Tooth",
    "Ze": "Huntsman Knife Lore",
    "Zd": "Huntsman Knife Gamma Doppler",
    "Jx": "Huntsman Knife Crimson Web",
    "Ws": "Falchion Knife Case Hardened (Blue Gem)",
    "Wt": "Falchion Knife Case Hardened (Gold Gem)",
    "WK": "Falchion Knife Doppler (Ruby)",
    "WL": "Falchion Knife Doppler (Sapphire)",
    "KV": "Falchion Knife Fade",
    "KU": "Falchion Knife Marble Fade",
    "KP": "Falchion Knife Tiger Tooth",
    "Za": "Falchion Knife Lore",
    "ZY": "Falchion Knife Gamma Doppler",
    "KX": "Falchion Knife Crimson Web",
    "Wu": "Shadow Daggers Knife Case Hardened (Blue Gem)",
    "WY": "Shadow Daggers Knife Doppler (Ruby)",
    "WZ": "Shadow Daggers Knife Doppler (Sapphire)",
    "Kn": "Shadow Daggers Knife Fade",
    "Kh": "Shadow Daggers Knife Marble Fade",
    "Km": "Shadow Daggers Knife Tiger Tooth",
    "Zo": "Shadow Daggers Knife Lore",
    "Zm": "Shadow Daggers Knife Gamma Doppler",
    "Ko": "Shadow Daggers Knife Crimson Web",
    "Zk": "Shadow Daggers Knife Autotronic",
    "Wv": "Talon Knife Case Hardened (Blue Gem)",
    "Ww": "Talon Knife Case Hardened (Gold Gem)",
    "Uu": "Talon Knife Doppler (Ruby)",
    "Uv": "Talon Knife Doppler (Sapphire)",
    "NM": "Talon Knife Fade",
    "Od": "Talon Knife Marble Fade",
    "Of": "Talon Knife Tiger Tooth",
    "NL": "Talon Knife Crimson Web",
    "NN": "Talon Knife Case Hardened",
    "Og": "Talon Knife Damascus Steel",
    "MT": "Hand Wraps Gloves Arboreal",
    "LP": "Hand Wraps Gloves Badlands",
    "MQ": "Hand Wraps Gloves Cobalt Skulls",
    "LR": "Hand Wraps Gloves Slaughter",
    "LS": "Hand Wraps Gloves Spruce DDPAT",
    "UB": "Hand Wraps Gloves CAUTION!",
    "UD": "Hand Wraps Gloves Constrictor",
    "UE": "Hand Wraps Gloves Desert Shamagh",
    "UC": "Hand Wraps Gloves Giraffe",
    "MS": "Hand Wraps Gloves Duct Tape",
    "UI": "Moto Gloves 3rd Commando Company",
    "UG": "Moto Gloves Blood Pressure",
    "UF": "Moto Gloves Finish Line",
    "LT": "Moto Gloves Boom!",
    "LU": "Moto Gloves Cool Mint",
    "LV": "Moto Gloves Eclipse",
    "MX": "Moto Gloves Polygon",
    "MU": "Moto Gloves POW!",
    "LW": "Moto Gloves Spearmint",
    "MW": "Moto Gloves Transport",
    "UM": "Specialist Gloves Field Agent",
    "UJ": "Specialist Gloves Lt. Commander",
    "UK": "Specialist Gloves Marble Fade",
    "UL": "Specialist Gloves Tiger Strike",
    "LX": "Specialist Gloves Crimson Kimono",
    "MJ": "Specialist Gloves Crimson Web",
    "LY": "Specialist Gloves Emerald Web",
    "MI": "Specialist Gloves Fade",
    "MK": "Specialist Gloves Mogul",
    "ML": "Specialist Gloves Buckshot",
    "UO": "Sport Gloves Big Game",
    "UQ": "Sport Gloves Nocts",
    "UP": "Sport Gloves Scarlet Shamagh",
    "UN": "Sport Gloves Slingshot",
    "Lc": "Sport Gloves Hedge Maze",
    "Ld": "Sport Gloves Pandora's Box",
    "Le": "Sport Gloves Superconductor",
    "MN": "Sport Gloves Vice",
    "MO": "Sport Gloves Amphibious",
    "MP": "Sport Gloves Bronze Morph",
    "T9": "Driver Gloves Black Tie",
    "UA": "Driver Gloves Queen Jaguar",
    "T8": "Driver Gloves Rezan the Red",
    "LM": "Driver Gloves Crimson Weave",
    "LN": "Driver Gloves Diamondback",
    "MY": "Driver Gloves King Snake",
    "LO": "Driver Gloves Lunar Weave",
    "Ma": "Driver Gloves Overtake",
    "Mb": "Driver Gloves Racing Green",
    "MZ": "Driver Gloves Imperial Plaid",
    "LH": "Bloodhound Gloves Bronzed",
    "LI": "Bloodhound Gloves Charred",
    "LJ": "Bloodhound Gloves Guerrila",
    "LK": "Bloodhound Gloves Snakebite",

}

# -----------------------
# Streamlit Page Setup
# -----------------------
st.set_page_config(
    page_title="Advanced Item Filter",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(
    """
    <style>
    body {
        background-color: #1e1e1e;
        color: #e6e6e6;
    }
    .stButton>button {
        background-color: #2d2d2d;
        color: white;
    }
    .stButton>button:hover {
        background-color: #3a3a3a;
    }
    .stTextInput>div>div>input {
        background-color: #252526;
        color: white;
        border: none;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------
# Sidebar - Qualities & Info
# -----------------------
st.sidebar.header("Item Qualities / Notes")
st.sidebar.markdown("""
**QUALITY CODES**
- ONLY FN 40
""")

# -----------------------
# Main Interface
# -----------------------
st.title("LIMITED Item Filter")

# Search input
query = st.text_input("Search by ID, Weapon, or Skin").lower()

# Sorting selectbox
sort_option = st.selectbox("Sort", ["A–Z", "Z–A"])

# Filter items
filtered_items = [
    (item_id, name)
    for item_id, name in ITEMS.items()
    if query in f"{item_id} {name}".lower()
]

# Sort items
filtered_items.sort(key=lambda x: x[1].lower(), reverse=(sort_option=="Z–A"))

# Display results
if filtered_items:
    for item_id, name in filtered_items:
        st.markdown(f"**{item_id}** → {name}")
else:
    st.info("No items match your search.")

# Copy to clipboard using st.text_area
st.text_area("Copy All Visible IDs", value="\n".join([i for i, _ in filtered_items]), height=100)

# Signature at bottom
st.markdown("<p style='text-align:right;color:#9a9a9a;'>by Marco🥒</p>", unsafe_allow_html=True)

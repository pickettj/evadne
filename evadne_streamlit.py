import streamlit as st
import pandas as pd
import random

# Page config
st.set_page_config(
    page_title="Evadne Chronicles",
    layout="wide"
)

# Custom CSS for burgundy theme with clear section differentiation
st.markdown("""
<style>
    .stApp {
        background-color: #2D0F1A;
    }

    .controlled {
        background: linear-gradient(90deg, #4A6741, #5C7A52);
        color: #F0F5EF;
        padding: 10px;
        border-radius: 8px;
        text-align: center;
        font-weight: bold;
        font-size: 18px;
        margin: 5px 0;
    }
    .risky {
        background: linear-gradient(90deg, #B8860B, #DAA520);
        color: #FFF8DC;
        padding: 10px;
        border-radius: 8px;
        text-align: center;
        font-weight: bold;
        font-size: 18px;
        margin: 5px 0;
    }
    .desperate {
        background: linear-gradient(90deg, #8B0000, #DC143C);
        color: #FFE4E1;
        padding: 10px;
        border-radius: 8px;
        text-align: center;
        font-weight: bold;
        font-size: 18px;
        margin: 5px 0;
        box-shadow: 0 4px 8px rgba(0,0,0,0.4);
    }
    .outcome-box {
        background: #3D1B26;
        color: #E8D5D8;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #8B3A62;
        margin: 20px 0;
        font-size: 16px;
        line-height: 1.6;
    }
    .rules-box {
        background: #4A2832;
        color: #F0E6E8;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        border: 1px solid #6B3A4A;
    }

    /* Main content styling */
    .main .block-container {
        background-color: rgba(45, 15, 26, 0.3);
        padding: 2rem;
        border-radius: 10px;
    }

    /* Section backgrounds - target the actual Streamlit containers */
    div[data-testid="column"]:has(.blood-points-content) {
        background: #2F3A2F !important;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        border: 1px solid #4A5A4A;
    }

    div[data-testid="column"]:has(.scene-params-content) {
        background: #2A2F3A !important;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        border: 1px solid #404A5A;
    }

    div[data-testid="column"]:has(.manual-outcome-content) {
        background: #3A2F2A !important;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        border: 1px solid #5A4A40;
    }

    div[data-testid="column"]:has(.dice-roll-content) {
        background: #2F2A3A !important;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        border: 1px solid #4A405A;
    }

    /* Overall section backgrounds */
    .setup-section {
        background: #3A1F28;
        padding: 20px;
        border-radius: 10px;
        margin: 15px 0;
        border: 1px solid #5A2F3C;
    }
    .outcome-section {
        background: #351C26;
        padding: 20px;
        border-radius: 10px;
        margin: 15px 0;
        border: 1px solid #552A38;
    }

    /* Header text styling */
    h1, h2, h3, h4 {
        color: #F5E6E9 !important;
    }

    /* Regular text styling */
    p, div, span, label {
        color: #E8D5D8 !important;
    }

    /* Make container text more readable */
    .stContainer h4 {
        color: white !important;
    }

    .stContainer label {
        color: white !important;
    }

    /* Widget styling for better integration */
    .stSelectbox > div > div {
        background-color: rgba(255, 255, 255, 0.1) !important;
        color: #F0E6E8 !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }

    .stNumberInput > div > div > input {
        background-color: rgba(255, 255, 255, 0.1) !important;
        color: #F0E6E8 !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }

    .stRadio > div {
        background-color: rgba(255, 255, 255, 0.05) !important;
        padding: 10px;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Load the CSV data
@st.cache_data
def load_prompts():
    # You'll need to upload your CSV file to the same directory as this script
    try:
        return pd.read_csv('rpg_prompts.csv')
    except FileNotFoundError:
        st.error("rpg_prompts.csv file not found. Please upload the CSV file.")
        return pd.DataFrame()

# Title
st.title("Evadne Chronicles")
st.markdown("*Solo RPG System - Blades in the Dark meets World of Darkness*")

# Rules Summary
st.markdown("### 📜 Rules Summary")
st.markdown("**Blood Points:** Represents both 'mana' and 'hit points' - Max: 7 (ancient times) | 10 (modern times); resets to total after scene")
st.markdown("**Ability Scores:** Social (3) - diplomacy, empathy, etiquette | Wits (2) - occult, research, notice | Action (1) - combat, athletics")
st.markdown("**Rolling:** Roll xd6 where x = ability score. 1-3 = failure | 4-5 = qualified success with complication | 6 = success | multiple 6s = critical success")

# Load prompts
prompts_df = load_prompts()

if prompts_df.empty:
    st.stop()

# Input Section
st.markdown("---")
st.header("⚙️ Setup Your Scene")

col1, col2 = st.columns([1, 2])

with col1:
    # Blood Points - using Streamlit's built-in container styling
    with st.container(border=True):
        st.markdown("#### 🩸 Blood Points")
        current_bp = st.number_input(
            "Current Blood Points",
            min_value=0,
            max_value=15,
            value=7,
            help="Max: 7 (ancient times) or 10 (modern times)"
        )

with col2:
    # Scene Parameters - using Streamlit's built-in container styling
    with st.container(border=True):
        st.markdown("#### 🎭 Scene Parameters")

        col2a, col2b = st.columns(2)

        with col2a:
            companions = st.selectbox(
                "Companions",
                ["no", "yes"],
                help="Is Evadne aided by companions?"
            )

            situation_type = st.selectbox(
                "Situation Type",
                ["combat", "social", "stealth", "action", "occult"],
                help="What type of challenge is this?"
            )

        with col2b:
            position = st.selectbox(
                "Position",
                ["controlled", "risky", "desperate"],
                help="How dangerous is this situation?"
            )

# Dramatic Position Display
st.markdown("### 🎯 Current Position")
if position == "controlled":
    st.markdown('<div class="controlled">🛡️ CONTROLLED - You act on your terms</div>', unsafe_allow_html=True)
elif position == "risky":
    st.markdown('<div class="risky">⚡ RISKY - Serious challenge, but of the kind Evadne has faced many times in the past</div>', unsafe_allow_html=True)
else:  # desperate
    st.markdown('<div class="desperate">💀 DESPERATE - Evadne is outmatched and/or consequences are dire</div>', unsafe_allow_html=True)

# Outcome Section
st.markdown("---")
st.header("🎲 Determine Outcome")

col3, col4 = st.columns([1, 1])

with col3:
    with st.container(border=True):
        st.markdown("#### 📊 Manual Outcome")
        manual_outcome = st.radio(
            "Select outcome directly:",
            ["failure", "partial", "success", "critical"],
            help="Choose the outcome manually"
        )

        use_manual = st.button("Use Manual Outcome", type="primary")

with col4:
    with st.container(border=True):
        st.markdown("#### 🎲 Roll Dice")
        ability_choice = st.selectbox(
            "Choose ability to roll:",
            ["Social (3d6)", "Wits (2d6)", "Action (1d6)"]
        )

        # Extract ability name and dice count
        ability_map = {
            "Social (3d6)": ("Social", 3),
            "Wits (2d6)": ("Wits", 2),
            "Action (1d6)": ("Action", 1)
        }

        ability_name, dice_count = ability_map[ability_choice]

        if st.button("🎲 Roll Dice", type="secondary"):
            # Roll dice
            rolls = [random.randint(1, 6) for _ in range(dice_count)]
            st.write(f"**Rolled {dice_count}d6:** {rolls}")

            # Determine outcome
            sixes = rolls.count(6)
            highest = max(rolls)

            if sixes >= 2:
                roll_outcome = "critical"
                st.success(f"🌟 **CRITICAL SUCCESS** - Multiple 6s!")
            elif highest >= 6:
                roll_outcome = "success"
                st.success(f"✅ **SUCCESS** - Rolled {highest}!")
            elif highest >= 4:
                roll_outcome = "partial"
                st.warning(f"⚠️ **PARTIAL SUCCESS** - Rolled {highest}")
            else:
                roll_outcome = "failure"
                st.error(f"❌ **FAILURE** - Rolled {highest}")

            # Auto-use this outcome
            use_manual = True
            manual_outcome = roll_outcome

# Generate Prompt
if use_manual or 'roll_outcome' in locals():
    outcome = manual_outcome if use_manual else roll_outcome

    # Determine blood points range
    if current_bp <= 3:
        bp_range = "low"
    elif current_bp <= 6:
        bp_range = "medium"
    elif current_bp >= 8:
        bp_range = "high"
    else:
        bp_range = "any"

    # Filter prompts - companion logic: if has companions, include both yes/no prompts; if alone, only no prompts
    if companions == "yes":
        companion_filter = (prompts_df['companions'] == "yes") | (prompts_df['companions'] == "no")
    else:
        companion_filter = (prompts_df['companions'] == "no")

    filtered_prompts = prompts_df[
        (prompts_df['situation_type'] == situation_type) &
        (prompts_df['position'] == position) &
        companion_filter &
        (prompts_df['outcome'] == outcome) &
        ((prompts_df['blood_points_range'] == bp_range) | (prompts_df['blood_points_range'] == 'any'))
    ]

    st.markdown("---")
    st.header("📖 Your Narrative Prompt")

    if not filtered_prompts.empty:
        # Select random prompt from matches
        selected_prompt = filtered_prompts.sample(1).iloc[0]

        # Display outcome in styled container
        st.markdown('<div class="outcome-box">', unsafe_allow_html=True)

        # Use regular markdown within the container
        st.markdown(f"**Situation:** {situation_type.title()} | **Position:** {position.title()} | **Companions:** {companions.title()}")
        st.markdown(f"**Outcome:** {outcome.title()}")
        st.markdown("---")
        st.markdown(selected_prompt['prompt'])

        st.markdown('</div>', unsafe_allow_html=True)

        # Show current blood points context
        if bp_range != "any":
            st.info(f"💡 This prompt considers your current state: **{bp_range.title()} Blood Points** ({current_bp} BP)")

    else:
        st.error("🚫 No matching prompt found for this combination. Try different parameters.")

        # Debug info
        with st.expander("🔍 Debug Info"):
            st.write(f"Looking for: {situation_type}, {position}, {companions}, {outcome}, {bp_range}")
            st.write(f"Available combinations in data:")
            debug_df = prompts_df.groupby(['situation_type', 'position', 'companions', 'outcome']).size().reset_index(name='count')
            st.dataframe(debug_df)

# Footer
st.markdown("---")
st.markdown("*Built for the Evadne Chronicles solo RPG system*")

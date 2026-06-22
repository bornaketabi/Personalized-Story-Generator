# app.py
import streamlit as st
from utils import StoryEngine


# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="AI Story Generator",
    page_icon="📚",
    layout="wide",
)

st.title("📚 AI Story Generator")
st.markdown("Generate personalized short stories tailored to the reader's age.")
st.markdown("---")


# ---------------------------------------------------------
# Sidebar — Age Bracket Selection
# ---------------------------------------------------------
st.sidebar.header("⚙️ Settings")

demo_role = st.sidebar.radio(
    "Reader Age Group:",
    [
        "Kindergarten Child (Ages 3-5)",
        "Elementary School Child (Ages 6-10)",
        "Middle School Child (Ages 11-13)",
        "High School Child (Ages 14-17)",
        "Adult Reader (Age 18+)",
    ],
)


# ---------------------------------------------------------
# Session State — User Profile
#
# Streamlit reruns the entire script on every interaction.
# session_state survives those reruns like a dictionary in memory.
# We rebuild the profile only when the age bracket changes.
# ---------------------------------------------------------
if "previous_role" not in st.session_state:
    st.session_state.previous_role = demo_role

if "user_session" not in st.session_state or st.session_state.previous_role != demo_role:
    st.session_state.previous_role = demo_role

    if "Adult" in demo_role:
        st.session_state.user_session = {
            "age_bracket": demo_role,
            "past_reads": ["Cyberpunk Matrix", "Shutter Island Project"],
            "favorite_genres": ["Cyberpunk", "Thriller"],
            "disliked_themes": ["Fairy Tale"],
        }
    else:
        st.session_state.user_session = {
            "age_bracket": demo_role,
            "past_reads": ["The Magic School Bus", "Finding Nemo"],
            "favorite_genres": ["Adventure", "Fable"],
            "disliked_themes": ["Horror", "Romance"],
        }

profile = st.session_state.user_session

if "character_name" not in st.session_state:
    st.session_state.character_name = ""


# ---------------------------------------------------------
# Profile Summary
# ---------------------------------------------------------
col_m1, col_m2 = st.columns(2)
col_m1.metric("Reader Age Group", profile["age_bracket"])
col_m2.metric("Favorite Genres", ", ".join(profile["favorite_genres"]))

st.markdown("---")


# ---------------------------------------------------------
# Main Character Selection
# ---------------------------------------------------------
st.subheader("👤 Main Character")

col_char1, col_char2 = st.columns([3, 1])

with col_char1:
    chosen_character = st.text_input(
        "Character name and description:",
        placeholder="e.g. A clumsy ninja, Barnaby the vintage owl",
        value=st.session_state.character_name,
    )
    st.session_state.character_name = chosen_character

with col_char2:
    st.write("")
    st.write("")
    if st.button("🎲 Random Character", use_container_width=True):
        st.session_state.character_name = StoryEngine.get_random_character()
        st.rerun()

st.write(f"Active character: **{st.session_state.character_name}**")
st.markdown("---")


# ---------------------------------------------------------
# Supported AI Providers
# Must match the branch strings in utils.py route_to_llm()
# ---------------------------------------------------------
supported_llms = [
    "ChatGPT (OpenAI)",
    "Gemini (Google)",
    "Claude (Anthropic)",
    "Grok (xAI)",
    "OpenRouter (All Models)",
]


# ---------------------------------------------------------
# Tabs
# ---------------------------------------------------------
tab1, tab2 = st.tabs(["🎯 Recommended Story", "🎨 Custom Story"])


# ---------------------------------------------------------
# Tab 1 — Recommended Story
# The AI picks the plot based on the user's profile,
# favorite genres, and reading history.
# ---------------------------------------------------------
with tab1:
    st.subheader("🤖 Recommended Story")
    st.caption("The AI picks a story idea based on your profile and reading history.")

    rec_genre = st.selectbox(
        "Genre",
        StoryEngine.get_genres_by_bracket(profile["age_bracket"]),
        key="rec_select",
    )
    rec_model = st.selectbox(
        "AI Model",
        supported_llms,
        key="rec_model",
    )

    if st.button("Generate Story", type="primary", key="rec_btn"):
        compiled_prompt = StoryEngine.generate_prompt(
            profile=profile,
            subject="",
            genre=rec_genre,
            word_count=200,
            character_name=st.session_state.character_name,
            mode="Personalized Recommendation",
        )
        with st.spinner("Writing your story..."):
            try:
                story_content = StoryEngine.route_to_llm(rec_model, compiled_prompt)
                st.success("Story generated!")
                st.write(story_content)
                profile["past_reads"].append(f"{rec_genre} story")
                st.toast("Reading history updated.")
            except Exception as e:
                st.error(f"Error: {e}")


# ---------------------------------------------------------
# Tab 2 — Custom Story
# The user controls every detail: topic, genre,
# word count, and which AI model to use.
# ---------------------------------------------------------
with tab2:
    st.subheader("✍️ Custom Story")
    st.caption("Fill in the details below and generate exactly the story you want.")

    col_ui1, col_ui2 = st.columns(2)

    with col_ui1:
        user_subject = st.text_input(
            "Story topic or plot",
            value="Discovering a glowing map in an attic",
        )
        user_genre = st.selectbox(
            "Genre",
            StoryEngine.get_genres_by_bracket(profile["age_bracket"]),
            key="custom_select",
        )

    with col_ui2:
        user_words = st.slider(
            "Word count",
            min_value=50,
            max_value=1000,
            value=250,
            step=50,
        )
        custom_model = st.selectbox(
            "AI Model",
            supported_llms,
            key="custom_model",
        )

    if st.button("Generate Story", type="primary", key="custom_btn"):
        compiled_prompt = StoryEngine.generate_prompt(
            profile=profile,
            subject=user_subject,
            genre=user_genre,
            word_count=user_words,
            character_name=st.session_state.character_name,
            mode="Custom Story",
        )
        with st.spinner("Writing your story..."):
            try:
                story_content = StoryEngine.route_to_llm(custom_model, compiled_prompt)
                st.success("Story generated!")
                st.write(story_content)
            except Exception as e:
                st.error(f"Error: {e}")
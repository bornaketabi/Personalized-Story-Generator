# utils.py
import os
import random

from dotenv import load_dotenv
from openai import OpenAI
from google import genai
from anthropic import Anthropic

load_dotenv()


class StoryEngine:

    @staticmethod
    def _get_key(env_var: str, provider_name: str) -> str:
        """
        Fetches an API key from environment variables.

        Args:
            env_var       (str): Variable name in the .env file.
            provider_name (str): Provider name for the error message.

        Returns:
            str: The API key.

        Raises:
            ValueError: If the key is missing from the .env file.
        """
        key = os.getenv(env_var)
        if not key:
            raise ValueError(
                f"{provider_name} API key not found. "
                f"Add {env_var} to your .env file."
            )
        return key

    @staticmethod
    def get_genres_by_bracket(bracket: str) -> list:
        """
        Returns age-appropriate genres for the given bracket.

        Args:
            bracket (str): Age bracket from the sidebar radio button.

        Returns:
            list: Genre strings for the dropdown menu.
        """
        if bracket in [
            "Kindergarten Child (Ages 3-5)",
            "Elementary School Child (Ages 6-10)",
        ]:
            return [
                "Fairy Tale",
                "Fable",
                "Bedtime Story",
                "Educational",
                "Animal Adventure",
                "Comedy",
            ]

        elif bracket == "Middle School Child (Ages 11-13)":
            return [
                "Sci-Fi",
                "Fantasy",
                "Mystery",
                "Adventure",
                "Superhero",
                "Comedy",
            ]

        elif bracket == "High School Child (Ages 14-17)":
            return [
                "Sci-Fi",
                "Fantasy",
                "Mystery",
                "Dystopian",
                "Adventure",
                "Comedy",
                "Cyberpunk",
            ]

        else:
            return [
                "Sci-Fi",
                "Fantasy",
                "Mystery",
                "Romance",
                "Horror",
                "Thriller",
                "Dystopian",
                "Cyberpunk",
                "Crime Fiction",
                "Erotic Romance",
                "Psychological Drama",
                "Dark Romance",
                "Relationship Drama",
            ]

    @staticmethod
    def get_random_character() -> str:
        """
        Returns one random character from the preset pool.

        Returns:
            str: A character name and short description.
        """
        pool = [
            "Leo the brave little lion cub",
            "Barnaby the eccentric old clockmaker",
            "Luna, a glowing neon blue butterfly",
            "Professor Pip, a talking pocket watch",
            "Max, an astronaut cat",
            "A mysterious ancient oak tree named Silas",
            "Oliver, a timid boy with a magic paintbrush",
            "Zara, a rebellious cyberpunk hacker",
        ]
        return random.choice(pool)

    @staticmethod
    def generate_prompt(
        profile: dict,
        subject: str,
        genre: str,
        word_count: int,
        character_name: str,
        mode: str,
    ) -> str:
        """
        Builds the full story prompt from all parameters.

        Args:
            profile        (dict): Active user session dictionary.
            subject        (str):  Custom plot line (Custom Story mode).
            genre          (str):  Selected genre.
            word_count     (int):  Target word count.
            character_name (str):  Main character name and description.
            mode           (str):  "Custom Story" or "Personalized Recommendation".

        Returns:
            str: The complete prompt ready to send to any LLM.
        """
        bracket = profile["age_bracket"]

        if "Child" in bracket or "School" in bracket:
            guardrail = (
                f"IMPORTANT: The target reader is a {bracket}. "
                f"The story must be strictly age-appropriate, wholesome, "
                f"and free of violence, explicit romance, or frightening concepts."
            )
        else:
            guardrail = (
                "The reader is an adult (18+). "
                "You may explore mature, complex, romantic, or existential themes."
            )

        history_context = ""
        if mode == "Personalized Recommendation":
            history_context = (
                f"\nPERSONALIZATION:\n"
                f"- Genres the user enjoys: {', '.join(profile['favorite_genres'])}\n"
                f"- Themes to avoid: {', '.join(profile['disliked_themes'])}\n"
                f"- Already read (do not repeat): {', '.join(profile['past_reads'])}\n"
            )

        plot_line = (
            subject
            if mode == "Custom Story"
            else "Create an original premise that fits the genre and user preferences."
        )

        return f"""
{guardrail}
{history_context}
Write a short story with these parameters:
- Main character: {character_name} (must be the central focus throughout)
- Plot / subject: {plot_line}
- Reader age group: {bracket}
- Genre: {genre}
- Length: approximately {word_count} words

Output the story text only. No title, no introduction, no commentary after the story ends.
"""

    @staticmethod
    def route_to_llm(provider: str, prompt: str) -> str:
        """
        Routes the prompt to the correct AI provider.

        Args:
            provider (str): Provider name from the dropdown in app.py.
            prompt   (str): The assembled story prompt.

        Returns:
            str: The generated story text.

        Raises:
            ValueError: If the API key is missing or provider is unknown.
        """
        if provider == "ChatGPT (OpenAI)":
            key = StoryEngine._get_key("OPENAI_API_KEY", "OpenAI")
            client = OpenAI(api_key=key)
            res = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
            )
            return res.choices[0].message.content

        elif provider == "Gemini (Google)":
            key = StoryEngine._get_key("GEMINI_API_KEY", "Gemini")
            client = genai.Client(api_key=key)
            res = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            return res.text

        elif provider == "Claude (Anthropic)":
            key = StoryEngine._get_key("ANTHROPIC_API_KEY", "Anthropic")
            client = Anthropic(api_key=key)
            res = client.messages.create(
                model="claude-3-5-sonnet-latest",
                max_tokens=1500,
                messages=[{"role": "user", "content": prompt}],
            )
            return res.content[0].text

        elif provider == "Grok (xAI)":
            # Grok uses an OpenAI-compatible API.
            # We reuse the OpenAI client and point it at xAI's server.
            key = StoryEngine._get_key("XAI_API_KEY", "Grok (xAI)")
            client = OpenAI(api_key=key, base_url="https://api.x.ai/v1")
            res = client.chat.completions.create(
                model="grok-3",
                messages=[{"role": "user", "content": prompt}],
            )
            return res.choices[0].message.content

        elif provider == "OpenRouter (All Models)":
            # OpenRouter gives access to many models through one key.
            # It also uses the OpenAI-compatible format.
            key = StoryEngine._get_key("OPEN_ROUTER_API_KEY", "OpenRouter")
            client = OpenAI(api_key=key, base_url="https://openrouter.ai/api/v1")
            res = client.chat.completions.create(
                model="meta-llama/llama-3.3-70b-instruct",
                messages=[{"role": "user", "content": prompt}],
            )
            return res.choices[0].message.content

        else:
            raise ValueError(
                f"Unknown provider: '{provider}'. "
                f"Check the supported_llms list in app.py."
            )
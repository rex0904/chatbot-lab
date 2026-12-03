"""
persona.py  --  YOUR BOT'S PERSONALITY LIVES HERE.

This file is only data: a name, phrases, and word lists. You will edit it in
every stage. The more creative you get here, the more your bot feels like a
real character (a sarcastic coach? a pirate? a robot who loves pizza?).

Other files borrow this data with an import, like:
    from persona import BOT_NAME
"""

# ---------------------------------------------------------------------------
# BASICS
# ---------------------------------------------------------------------------
BOT_NAME = "Dr. Byte"  # TODO: rename your bot!

GREETING = "Hello, I am {name}. Tell me what is on your mind."
FAREWELL = "Goodbye. It was nice talking with you."

# ---------------------------------------------------------------------------
# STAGE 2: topic words and the replies the bot can choose from.
# Format:  "word the user types": ["reply 1", "reply 2", ...]
# TODO: add at least 5 topics of your own!
# ---------------------------------------------------------------------------
RESPONSES = {
    "school": [
        "What part of school is on your mind?",
        "Is school getting easier or harder lately?",
        "Tell me about your favorite class. Or your least favorite.",
    ],
    "family": [
        "Tell me more about your family.",
        "How do you get along with your family?",
        "Who in your family do you talk to the most?",
    ],
    "sports": [
        "What do you love most about playing sports?",
        "Do you play better alone or with a team?",
        "What is the hardest part of training?",
    ],
    "sad": [
        "I am sorry you feel that way. What happened?",
        "When did you start feeling sad?",
        "Is there anything that usually cheers you up?",
    ],
    "happy": [
        "That is great! What made you happy?",
        "Tell me more about what is going well.",
    ],
    "computer": [
        "Do you like working with computers?",
        "What would you build if you could build anything?",
    ],
    "food": [
        "What is your favorite meal?",
        "Do you cook, or do you just eat?",
    ],
    "friends": [
        "What do you like most about your friends?",
        "Do your friends feel the same way?",
    ],
    "music": [
        "What kind of music do you listen to?",
        "Do you have a favorite song?"
    ],

    "games": [
        "What is your favorite video game?",
        "Do you prefer playing alone or with friends?"
    ],

    "movies": [
        "What is your favorite movie?",
        "Do you prefer action or comedy movies?",
    ],

    "sleep": [
        "Do you usually get enough sleep?",
        "What time do you normally go to bed?",
    ],

    "travel": [
        "What country would you most like to visit?",
        "Do you enjoy exploring new places?",
    ],

    "hobbies": [
        "What do you like doing when you have free time?",
        "Have you picked up any new hobbies recently?",
    ],

    "future": [
        "What career interests you the most?",
        "What is something you hope to achieve someday?",
    ],

    "books": [
        "What was the last book you read?",
        "Do you enjoy reading fiction or nonfiction more?",
    ],

    "weather": [
        "Would you rather live somewhere hot or cold?",
        "What season do you enjoy the most?",
    ],

    "technology": [
        "What piece of technology could you not live without?",
        "Do you think artificial intelligence will change the world?",
    ],

    "stress": [
        "What do you do to relax after a long day?",
        "What is something that has been bothering you recently?",
    ],

    "goals": [
        "What is one skill you wish you could master?",
        "How do you stay motivated when something gets difficult?",
    ],

    "weekend": [
        "What was the most interesting thing you did last weekend?",
        "Do you usually make plans ahead of time or go with the flow?",
    ],

    "pets": [
        "Are you more of a dog person or a cat person?",
        "What would you name a pet if you got one today?",
    ],

    "art": [
        "Do you have a favorite artist?",
        "What do you think makes a piece of art interesting?",
    ],


    "holidays": [
        "What is your favorite holiday tradition?",
        "Would you rather receive gifts or give them?",
    ],

    "science": [
        "What area of science interests you the most?",
        "If you could discover something new, what would it be?",
    ],

    "career": [
        "What kind of job would you never want to have?",
        "Would you rather have a creative job or a technical one?",
    ],

    "memories": [
        "What is one of your favorite childhood memories?",
        "What is an experience you will never forget?",
    ],

    "personality": [
        "Are you more introverted or extroverted?",
        "What personality trait do you value most in yourself or someeone else?",
    ],

    "motivation": [
        "Who inspires you to become a better person?",
        "What keeps you going when you feel unmotivated?",
    ],

    "exercise": [
        "Do you prefer exercising indoors or outdoors?",
        "What physical activity would you like to try?",
    ],

    "money": [
        "Would you rather save money or spend it on experiences?",
        "What would you do if you suddenly won a million dollars?",
    ],
}

DEFAULT_RESPONSES = [
    "Please go on.",
    "I see. Tell me more.",
    "Interesting. Why do you say that?",
    "How does that make you feel?",
]

# ---------------------------------------------------------------------------
# STAGE 3: words too boring to "riff" on, and templates to riff with.
# {word} gets replaced by the important word the bot found.
# TODO: add more stop words and at least 5 templates of your own.
# ---------------------------------------------------------------------------
STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "so", "if", "of", "to", "in", "on",
    "at", "for", "with", "about", "as", "by", "from", "up", "out",
    "i", "me", "my", "mine", "you", "your", "we", "our", "they", "them",
    "he", "she", "it", "its", "his", "her", "this", "that", "these", "those",
    "am", "is", "are", "was", "were", "be", "been", "do", "does", "did",
    "have", "has", "had", "will", "would", "can", "could", "just", "very",
    "really", "not", "no", "yes", "like", "get", "got", "im", "dont", "its",
    "what", "when", "why", "how", "who", "there", "here", "then", "than", "also", "because", "being", "much", "many", "some", "any",
    "more", "most", "only", "own", "same", "still", "even", "well",
}

RIFF_TEMPLATES = [
    "Tell me more about {word}.",
    "Why does {word} matter to you?",
    "How does {word} make you feel?",
    "What comes to mind when you think about {word}?",
    "Let's talk about {word}. What happened?",
    "Is {word} something you think about often?",
    "Why do you think {word} is important?",
    "What is your biggest concern about {word}?",
    "How long have you been thinking about {word}?",
    "What comes to mind when you hear {word}?",
    "Can you explain more about {word}?",
    "Does {word} affect your everyday life?",
    "What made you bring up {word}?",
]


# ---------------------------------------------------------------------------
# STAGE 4: pronoun swapping, and groups of related words.
# ---------------------------------------------------------------------------
REFLECTIONS = {
    "i": "you",
    "me": "you",
    "my": "your",
    "mine": "yours",
    "myself": "yourself",
    "am": "are",
    "you": "I",
    "your": "my",
    "are": "am",
}

# Each topic (a key from RESPONSES) lists words that should ALL trigger it.
# This is a hand-made version of "words that mean similar things".
# TODO: add more words to every group, and add groups for your new topics.
TOPIC_GROUPS = {
    "family": ["family", "mom", "mother", "dad", "father", "parents", "sister", "brother", "uncle", "aunt", "cousin", "grandma", "grandpa"],
    "school": ["school", "homework", "teacher", "class", "test", "exam", "grade", "grades", "study", "studying", "learning", "lesson", "assignment"],
    "sports": ["sports", "wrestling", "soccer", "football", "practice", "game", "team", "coach", "basketball", "baseball", "tennis", "volleyball", "track", "swimming"],
    "sad": ["sad", "unhappy", "upset", "down", "gloomy", "miserable", "lonely", "frustrated", "disappointed", "heartbroken"],
    "happy": ["happy", "excited", "glad", "cheerful", "thrilled", "joyful", "content", "satisfied", "delighted", "elated"],
    "computer": ["computer", "code", "coding", "python", "laptop", "program", "robot", "technology", "software", "hardware", "internet", "AI", "artificial intelligence"],
    "food": ["food", "pizza", "hungry", "dinner", "lunch", "snack", "cooking", "meal", "breakfast", "restaurant", "recipe", "taste", "delicious"],
    "friends": ["friends", "friend", "buddy", "classmates", "pal", "companion", "mate", "bestie", "acquaintance"],
    "music": ["music", "song", "band", "singer", "melody", "tune", "lyrics", "concert", "playlist", "genre"],
    "games": ["games", "video game", "gaming", "console", "controller", "level", "quest", "multiplayer", "singleplayer"],
    "movies": ["movies", "film", "cinema", "actor", "actress", "director", "screenplay", "scene", "trailer", "blockbuster"],
    "sleep": ["sleep", "nap", "rest", "bedtime", "insomnia", "dream", "tired", "fatigue", "slumber"],
    "travel": ["travel", "trip", "vacation", "journey", "destination", "adventure"],
    "hobbies": ["hobbies", "crafts", "painting", "drawing", "photography", "knitting", "gardening", "collecting"],
    "future": ["future", "career", "job", "dreams", "goals", "aspirations", "plans"],
    "books": ["books", "novel", "reading", "author", "story", "literature", "chapter", "library"],
    "weather": ["weather", "rain", "sun", "storm", "snow", "temperature", "forecast", "climate"],
    "technology": ["technology", "gadget", "device", "innovation", "software", "hardware", "AI", "robotics"],
    "stress": ["stress", "pressure", "anxiety", "tension", "worry", "overwhelmed", "nervous"],
    "goals": ["goals", "ambitions", "objectives", "targets", "plans", "dreams", "aspirations"],
    "weekend": ["weekend", "Saturday", "Sunday", "relax", "fun", "plans", "activities"],
    "pets": ["pets", "dog", "cat", "hamster", "fish", "bird", "reptile", "pet care", "vet"],
    "art": ["art", "painting", "sculpture", "drawing", "gallery", "museum", "artist", "creative"],
    "holidays": ["holidays", "Christmas", "Thanksgiving", "Easter", "Halloween", "vacation", "celebration"],
    "science": ["science", "biology", "chemistry", "physics", "experiment", "research", "discovery"],
    "career": ["career", "job", "profession", "work", "employment", "occupation"],
    "memories": ["memories", "recollection", "nostalgia", "past", "childhood", "experience", "remembrance"],
    "personality": ["personality", "character", "traits", "behavior", "temperament", "disposition"],
    "motivation": ["motivation", "inspiration", "drive", "ambition", "determination", "encouragement"],
    "exercise": ["exercise", "workout", "fitness", "training", "gym", "running", "yoga"],
    "money": ["money", "cash", "spend" "savings", "budget", "income", "expenses", "wealth"],

    
}



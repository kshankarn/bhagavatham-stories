from .canto1 import CANTO_1_STORIES
from .canto2 import CANTO_2_STORIES
from .canto3 import CANTO_3_STORIES
from .canto4 import CANTO_4_STORIES
from .canto5 import CANTO_5_STORIES
from .canto6 import CANTO_6_STORIES
from .canto7 import CANTO_7_STORIES

# Combine all stories in order
BHAGAVATHAM_STORIES = CANTO_1_STORIES + CANTO_2_STORIES + CANTO_3_STORIES + CANTO_4_STORIES + CANTO_5_STORIES + CANTO_6_STORIES + CANTO_7_STORIES

# Helper function to get chapters by canto
def get_chapters_by_canto(canto_number):
    """Returns a list of chapters for a specific canto."""
    return [story for story in BHAGAVATHAM_STORIES if story['canto'] == canto_number]

# Helper function to get story by canto and chapter
def get_story(canto, chapter):
    """Returns a specific story by canto and chapter number."""
    for story in BHAGAVATHAM_STORIES:
        if story['canto'] == canto and story['chapter'] == chapter:
            return story
    return None

# Get available cantos
def get_cantos():
    """Returns a list of unique canto numbers."""
    return sorted(list(set(story['canto'] for story in BHAGAVATHAM_STORIES)))

__all__ = ['BHAGAVATHAM_STORIES', 'get_chapters_by_canto', 'get_story', 'get_cantos']

"""
Script to add image URLs to all chapters in canto1.py and canto2.py
"""

import re

# Spiritual/meditation themed images from Unsplash
canto1_images = [
    "https://images.unsplash.com/photo-1604608672516-f1b9b1a4a0e0?w=800&q=80",  # Ch 1: Meditation/Sages
    "https://images.unsplash.com/photo-1532965119518-c0450e1bb4da?w=800&q=80",  # Ch 2: Divine light
    "https://images.unsplash.com/photo-1545224144-b38cd309ef69?w=800&q=80",  # Ch 3: Krishna/spiritual
    "https://images.unsplash.com/photo-1582510003544-4d00b7f74220?w=800&q=80",  # Ch 4: Sage Narada
    "https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=800&q=80",  # Ch 5: Teaching
    "https://images.unsplash.com/photo-1588392382834-a891154bca4d?w=800&q=80",  # Ch 6: Conversation
    "https://images.unsplash.com/photo-1509023464722-18d996393ca8?w=800&q=80",  # Ch 7: Warrior/justice
    "https://images.unsplash.com/photo-1513297887119-d46091b24bfa?w=800&q=80",  # Ch 8: Prayer/devotion
    "https://images.unsplash.com/photo-1518611012118-696072aa579a?w=800&q=80",  # Ch 9: Death/transition
    "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800&q=80",  # Ch 10: Journey/departure
    "https://images.unsplash.com/photo-1570221622224-3bb8f08f166c?w=800&q=80",  # Ch 11: Palace/city
    "https://images.unsplash.com/photo-1519125323398-675f0ddb6308?w=800&q=80",  # Ch 12: Birth/new life
    "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800&q=80",  # Ch 13: Forest/renunciation
    "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800&q=80",  # Ch 14: Disappearance
    "https://images.unsplash.com/photo-1519904981063-b0cf448d479e?w=800&q=80",  # Ch 15: Mountains/retirement
    "https://images.unsplash.com/photo-1469854523086-cc02fe5d8800?w=800&q=80",  # Ch 16: Bull/dharma
    "https://images.unsplash.com/photo-1535930891776-0c2dfb7fda1a?w=800&q=80",  # Ch 17: Kali/darkness
    "https://images.unsplash.com/photo-1542267207-f8127b454605?w=800&q=80",  # Ch 18: Curse/snake
    "https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=800&q=80",  # Ch 19: Sukadeva/appearance
]

canto2_images = [
    "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800&q=80",  # Ch 1: Death/mortality
    "https://images.unsplash.com/photo-1444080748397-f442aa95c3e5?w=800&q=80",  # Ch 2: Sacrifice/ritual
    "https://images.unsplash.com/photo-1532965119518-c0450e1bb4da?w=800&q=80",  # Ch 3: Pure devotion
    "https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=800&q=80",  # Ch 4: Transcendentalist
    "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800&q=80",  # Ch 5: Cause of causes
    "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800&q=80",  # Ch 6: Free will
    "https://images.unsplash.com/photo-1535930891776-0c2dfb7fda1a?w=800&q=80",  # Ch 7: Passion/ignorance
    "https://images.unsplash.com/photo-1532965119518-c0450e1bb4da?w=800&q=80",  # Ch 8: Goodness from ignorance
    "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800&q=80",  # Ch 9: Mysteries
    "https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=800&q=80",  # Ch 10: Renunciation
]

def add_images_to_file(filename, images):
    """Add image URLs to chapter dictionaries in the file"""
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all chapter definitions and add image field
    chapter_pattern = r'(\{\s*\n\s*"canto":\s*\d+,\s*\n\s*"chapter":\s*(\d+),\s*\n\s*"title":\s*"[^"]+",)\s*\n(\s*"content":)'
    
    def replace_chapter(match):
        chapter_num = int(match.group(2))
        if chapter_num <= len(images):
            image_url = images[chapter_num - 1]
            return f'{match.group(1)}\n        "image": "{image_url}",\n{match.group(3)}'
        return match.group(0)
    
    modified_content = re.sub(chapter_pattern, replace_chapter, content)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(modified_content)
    
    print(f"Updated {filename}")

# Update both files
add_images_to_file('stories/canto1.py', canto1_images)
add_images_to_file('stories/canto2.py', canto2_images)

print("All chapters updated with images!")

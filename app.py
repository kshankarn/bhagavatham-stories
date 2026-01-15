from flask import Flask, render_template, request, url_for, jsonify, make_response
from datetime import datetime
from stories import BHAGAVATHAM_STORIES, get_chapters_by_canto, get_story, get_cantos

app = Flask(__name__)

@app.route('/sitemap.xml')
def sitemap():
    """Generate XML sitemap for search engines."""
    from urllib.parse import quote
    
    # Build sitemap XML with proper escaping
    xml_lines = ['<?xml version="1.0" encoding="UTF-8"?>']
    xml_lines.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')
    
    # Add homepage
    home_url = url_for('home', _external=True)
    xml_lines.append('  <url>')
    xml_lines.append(f'    <loc>{home_url}</loc>')
    xml_lines.append(f'    <lastmod>{datetime.now().strftime("%Y-%m-%d")}</lastmod>')
    xml_lines.append('    <changefreq>daily</changefreq>')
    xml_lines.append('    <priority>1.0</priority>')
    xml_lines.append('  </url>')
    
    # Add all chapter pages
    for story in BHAGAVATHAM_STORIES:
        # Manually construct URL to ensure proper escaping
        chapter_url = url_for('home', canto=story['canto'], chapter=story['chapter'], _external=True)
        # Replace & with &amp; for XML
        chapter_url = chapter_url.replace('&', '&amp;')
        
        xml_lines.append('  <url>')
        xml_lines.append(f'    <loc>{chapter_url}</loc>')
        xml_lines.append(f'    <lastmod>{datetime.now().strftime("%Y-%m-%d")}</lastmod>')
        xml_lines.append('    <changefreq>weekly</changefreq>')
        xml_lines.append('    <priority>0.8</priority>')
        xml_lines.append('  </url>')
    
    xml_lines.append('</urlset>')
    
    sitemap_xml = '\n'.join(xml_lines)
    
    response = make_response(sitemap_xml)
    response.headers['Content-Type'] = 'application/xml; charset=utf-8'
    return response

@app.route('/robots.txt')
def robots():
    """Generate robots.txt file for search engine crawlers."""
    robots_txt = '''User-agent: *
Allow: /
Disallow: /api/

Sitemap: {}'''.format(url_for('sitemap', _external=True))
    
    response = make_response(robots_txt)
    response.headers['Content-Type'] = 'text/plain'
    return response

@app.route('/googlec0776062822f55c7.html')
def google_verification():
    """Google Search Console verification file."""
    return 'google-site-verification: googlec0776062822f55c7.html'

@app.route('/api/chapters/<int:canto>')
def get_chapters(canto):
    """API endpoint to get chapters for a specific canto."""
    chapters = get_chapters_by_canto(canto)
    return jsonify([{
        'chapter': ch['chapter'],
        'title': ch['title']
    } for ch in chapters])

@app.route('/')
def home():
    # Calculate which story to show based on 5-minute intervals
    now = datetime.now()
    total_chapters = len(BHAGAVATHAM_STORIES)

    # Allow manual canto and chapter selection via query params
    selected_canto = request.args.get('canto', type=int)
    selected_chapter = request.args.get('chapter', type=int)
    
    if selected_canto and selected_chapter:
        current_story = get_story(selected_canto, selected_chapter)
        if current_story:
            selection_mode = 'manual'
        else:
            # If invalid canto/chapter, fall back to auto mode
            selection_mode = 'auto'
            midnight = now.replace(hour=0, minute=0, second=0, microsecond=0)
            minutes_since_midnight = int((now - midnight).total_seconds() / 60)
            five_minute_intervals = minutes_since_midnight // 5
            story_index = five_minute_intervals % total_chapters
            current_story = BHAGAVATHAM_STORIES[story_index]
    else:
        selection_mode = 'auto'
        midnight = now.replace(hour=0, minute=0, second=0, microsecond=0)
        minutes_since_midnight = int((now - midnight).total_seconds() / 60)
        five_minute_intervals = minutes_since_midnight // 5
        story_index = five_minute_intervals % total_chapters
        current_story = BHAGAVATHAM_STORIES[story_index]

    # Get current story's position in the list
    story_index = BHAGAVATHAM_STORIES.index(current_story)
    
    # Calculate next/previous story
    next_index = (story_index + 1) % total_chapters
    prev_index = (story_index - 1) % total_chapters
    next_story = BHAGAVATHAM_STORIES[next_index]
    prev_story = BHAGAVATHAM_STORIES[prev_index]

    # Calculate next change time for auto-rotation display
    current_five_min_block = (now.minute // 5) * 5
    next_change_minute = (current_five_min_block + 5) % 60
    next_change_hour = now.hour if next_change_minute > now.minute else (now.hour + 1) % 24

    # Get all available cantos and chapters for current canto
    cantos = get_cantos()
    current_canto_chapters = get_chapters_by_canto(current_story['canto'])
    
    # Generate SEO-friendly description
    content_preview = current_story['content'][:200].replace('<p>', '').replace('</p>', '').strip()
    if len(current_story['content']) > 200:
        content_preview += '...'

    return render_template(
        'index.html',
        story=current_story,
        date=now.strftime("%B %d, %Y %I:%M %p"),
        next_change=f"{next_change_hour:02d}:{next_change_minute:02d}",
        total_chapters=total_chapters,
        next_story=next_story,
        prev_story=prev_story,
        selection_mode=selection_mode,
        cantos=cantos,
        current_canto_chapters=current_canto_chapters,
        content_preview=content_preview
    )

if __name__ == '__main__':
    app.run(debug=True)

"""Update every website image area. Run: python update-images.py

Works in both the source checkout (dist/) and the downloadable website root.
Uses only the Python standard library. Filenames can contain spaces or symbols.
"""
import html
import json
import re
from pathlib import Path
from urllib.parse import quote

BASE = Path(__file__).resolve().parent
ROOT = BASE / 'dist' if (BASE / 'dist' / 'index.html').is_file() else BASE
EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.avif'}
GROUPS = ('portrait', 'social', 'work', 'interest')

def images(folder):
    folder.mkdir(parents=True, exist_ok=True)
    return sorted((p for p in folder.iterdir() if p.is_file() and not p.name.startswith('.')
                   and p.suffix.lower() in EXTENSIONS), key=lambda p: (p.name.casefold(), p.name))

def url(path):
    return quote(path.relative_to(ROOT).as_posix(), safe='/')

def set_attr(tag, key, value):
    pattern = r'\s' + re.escape(key) + r'="[^"]*"'
    tag = re.sub(pattern, '', tag)
    if value is None:
        return tag
    return tag[:-1] + ' ' + key + '="' + html.escape(value, quote=True) + '">'

def main():
    page = ROOT / 'index.html'
    if not page.is_file():
        raise SystemExit('index.html was not found. Keep this script beside index.html or dist/.')
    markup = page.read_text(encoding='utf-8')
    gallery = {group: [p.name for p in images(ROOT / 'gallery' / group)] for group in GROUPS}
    (ROOT / 'gallery' / 'photos.json').write_text(json.dumps(gallery, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Gallery: ' + ', '.join(f'{group} {len(names)}' for group, names in gallery.items()))
    posters = []
    def slider(match):
        card = match.group(0)
        folder = html.unescape(re.search(r'data-image-folder="([^"]+)"', card).group(1))
        title = html.unescape(re.search(r'<h3>(.*?)</h3>', card).group(1))
        files = images(ROOT / folder)
        slides = [{'src': url(p), 'alt': title + ': ' + p.stem} for p in files]
        card = re.sub(r'data-pmu-slides="[^"]*"', lambda _: 'data-pmu-slides="' + html.escape(json.dumps(slides, ensure_ascii=False), quote=True) + '"', card)
        def first_image(m):
            tag = set_attr(m.group(), 'src', slides[0]['src'] if slides else None)
            tag = set_attr(tag, 'alt', slides[0]['alt'] if slides else '')
            # These folders contain images in their intended orientation.
            tag = set_attr(tag, 'class', None)
            return set_attr(tag, 'style', None if slides else 'display:none')
        card = re.sub(r'<img\b[^>]*>', first_image, card, count=1)
        if folder == 'pmu-images/micro-pmu' and files:
            posters.append(url(files[0]))
        print(title + ': ' + str(len(slides)) + ' images')
        return card
    markup, count = re.subn(r'<article\b[^>]*data-image-folder="pmu-images/[^\"]+"[^>]*>.*?</article>', slider, markup, flags=re.S)
    if count != 2:
        raise SystemExit('Expected two PMU sliders. No HTML changes were saved; use the current website template.')
    def work_image(match):
        tag = match.group()
        folder = html.unescape(re.search(r'data-image-folder="([^"]+)"', tag).group(1))
        files = images(ROOT / folder)
        tag = set_attr(tag, 'src', url(files[0]) if files else None)
        tag = set_attr(tag, 'style', None if files else 'display:none')
        print(folder + ': ' + (files[0].name if files else 'empty; image hidden'))
        return tag
    markup = re.sub(r'<img\b[^>]*data-image-folder="work-images/[^\"]+"[^>]*>', work_image, markup)
    # Keep the video preview linked to a current micro-PMU photo too.
    def video(match):
        return set_attr(match.group(), 'poster', posters[0] if posters else None)
    markup = re.sub(r'<video\b[^>]*>', video, markup)
    page.write_text(markup, encoding='utf-8')
    print('All image references updated. Upload the updated website files to publish your changes.')

if __name__ == '__main__':
    main()

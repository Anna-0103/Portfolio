"""Content loading and path checks; independent of Streamlit."""
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent

INTRODUCTORY = 'Introductory project'
CATEGORY_ORDER = (
    'Business applications & analytics',
    'Workflows & automation',
    'Research',
    'Model development',
)


def category_options(projects):
    """Introductory work is in All projects, without an extra filter button."""
    present = {p['category'] for p in projects} - {INTRODUCTORY}
    ordered = [category for category in CATEGORY_ORDER if category in present]
    return ['All projects'] + ordered + sorted(present - set(ordered))


def filter_projects(projects, query='', category='All projects'):
    search = query.strip().casefold()
    return [p for p in projects
            if (category == 'All projects' or p['category'] == category)
            and search in ' '.join([p['title'], p['summary'], p['category']] + p['tools']).casefold()]


def project_file(project, relative):
    base = (ROOT / 'projects' / project['id']).resolve()
    target = (base / relative).resolve()
    if not target.is_relative_to(base) or not target.is_file():
        raise ValueError(f"Missing or invalid project file: {project['id']}/{relative}")
    return target


def load_projects():
    projects = []
    for path in sorted((ROOT / 'projects').glob('*/project.json')):
        item = json.loads(path.read_text(encoding='utf-8'))
        for field in ('id', 'title', 'summary', 'category', 'tools', 'status', 'order', 'sections', 'artifacts', 'links'):
            if field not in item:
                raise ValueError(f'{path}: missing {field}')
        if item['id'] != path.parent.name:
            raise ValueError(f'{path}: id must equal folder name')
        for artifact in item['artifacts']:
            project_file(item, artifact['path'])
            if artifact.get('preview'):
                project_file(item, artifact['preview'])
        for link in item['links']:
            parsed = urlparse(link['url'])
            if parsed.scheme != 'https' or not parsed.netloc:
                raise ValueError(f'{path}: invalid HTTPS link')
        projects.append(item)
    return sorted(projects, key=lambda x: x['order'])

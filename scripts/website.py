# SPDX-FileCopyrightText: 2026 Łukasz Gieryk
# SPDX-License-Identifier: MIT

"""Render localized catalogue pages and copy their public resources."""

from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import shutil

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markdown_it import MarkdownIt
from markupsafe import Markup

from content import read_markdown


LEVELS = [('curious', '🧒'), ('explorer', '🧑‍🎓'), ('einstein', '🧑‍🔬')]


def topic_level(age):
    if age is None:
        return ''
    if isinstance(age, bool) or not isinstance(age, int) or age < 1:
        raise ValueError('suggested_age must be a positive integer')
    return 'curious' if age <= 10 else 'explorer' if age <= 14 else 'einstein'


def translation_keys(value, prefix=''):
    keys = set()
    for key, child in value.items():
        path = f'{prefix}.{key}' if prefix else key
        if isinstance(child, dict):
            keys.update(translation_keys(child, path))
        else:
            keys.add(path)
    return keys


def group_credits(records):
    groups = {}
    for label, notice in records:
        key = (tuple(sorted(notice.copyrights)), tuple(sorted(notice.licenses)), notice.extra)
        group = groups.setdefault(key, dict(labels=[], copyrights=notice.copyrights,
                                            licenses=notice.licenses, extra=notice.extra))
        if label not in group['labels']:
            group['labels'].append(label)
    return list(groups.values())


def build_site(root: Path, output: Path, project_ids, selected_languages, load_mapping, read_notice):
    metadata = {project_id: load_mapping(root / 'projects' / project_id / 'metadata.yml')
                for project_id in project_ids}
    for project_id, entry in metadata.items():
        if not {'pl', 'en'} <= entry['content'].keys():
            raise ValueError(f'{project_id}: both pl and en descriptions are required')
    codes = sorted(set(selected_languages or [code for entry in metadata.values() for code in entry['content']]))
    locales = {code: load_mapping(root / 'web' / 'loc' / f'{code}.yaml') for code in codes}
    reference_keys = translation_keys(next(iter(locales.values())))
    for code, locale in locales.items():
        if translation_keys(locale) != reference_keys:
            raise ValueError(f'{code}: translation keys differ: {sorted(translation_keys(locale) ^ reference_keys)}')
    languages = [dict(code=code, **locales[code]['language']) for code in codes]
    environment = Environment(loader=FileSystemLoader([root / 'web' / 'templates', root / 'web' / 'pages']),
                              undefined=StrictUndefined, autoescape=True,
                              trim_blocks=True, lstrip_blocks=True)
    notices = {}
    shared_records = []
    project_records = {}

    def record(path):
        notice = read_notice(root, path)
        notices[notice.source] = notice
        return notice

    for directory in ('css', 'js', 'images'):
        source = root / 'web' / 'static' / directory
        if not source.exists():
            continue
        shutil.copytree(source, output / 'assets' / directory)
        for path in source.rglob('*'):
            if path.is_file() and not path.name.endswith('.license'):
                label = path.relative_to(source).as_posix() if directory == 'images' else 'credits_software'
                shared_records.append((label, record(path)))
    for path in (root / 'web' / 'templates').glob('*.j2'):
        shared_records.append(('credits_software', record(path)))
    shared_records.append(('credits_shared_text', record(root / 'owl' / 'instructions.md')))
    for code in codes:
        shared_records.append(('credits_shared_text', record(root / 'web' / 'loc' / f'{code}.yaml')))
        for path in sorted((root / 'web' / 'pages' / code).rglob('*')):
            if path.is_file() and path.suffix in ('.j2', '.md'):
                shared_records.append(('credits_shared_text', record(path)))
    for project_id in project_ids:
        project = root / 'projects' / project_id
        records = [('credits_project_text', record(project / 'metadata.yml'))]
        if (project / 'owl.md').is_file():
            records.append(('credits_project_text', record(project / 'owl.md')))
        assets = []
        for path in sorted((project / 'assets').rglob('*')):
            if path.is_file() and not path.name.endswith('.license'):
                assets.append((path.relative_to(project).as_posix(), record(path)))
        project_records[project_id] = dict(
            content=records,
            illustration=[('credits_illustration', record(project / 'preview.webp'))],
            assets=assets,
        )
        target = output / 'assets' / 'projects' / project_id
        target.mkdir(parents=True)
        shutil.copy2(project / 'preview.webp', target / 'preview.webp')
        shutil.copy2(project / 'preview.webp.license', target / 'preview.webp.license')
    (output / 'licenses').mkdir()
    for identifier in sorted({identifier for notice in notices.values() for identifier in notice.licenses}):
        shutil.copy2(root / 'LICENSES' / f'{identifier}.txt', output / 'licenses' / f'{identifier}.txt')

    css_versions = {
        name: sha256((output / 'assets' / 'css' / name).read_bytes()).hexdigest()[:12]
        for name in ('ami-palette.css', 'site.css')
    }

    def write(template, destination, **context):
        destination.write_text(environment.get_template(template).render(**context) + '\n', encoding='utf-8')

    write('redirect.html.j2', output / 'index.html', languages=languages, language_codes=codes)
    for code, locale in locales.items():
        projects = []
        for project_id, entry in metadata.items():
            if code not in entry['content']:
                continue
            content = entry['content'][code]
            tags = entry.get('tags', [])
            if not isinstance(tags, list) or not all(isinstance(tag, str) for tag in tags):
                raise ValueError(f'{project_id}: tags must be a list of identifiers')
            level = topic_level(entry.get('suggested_age'))
            projects.append(dict(
                id=project_id, number=project_id.split('-', 1)[0],
                version=entry['version'], title=content['title'],
                description=content['description'], tags=tags,
                tag_labels=[locale['tags'][tag] for tag in tags], level=level,
                level_label=locale['levels'][level] if level else '',
                level_icon=dict(LEVELS).get(level, ''), age=entry.get('suggested_age'),
                requirements=[locale['requirements'][item] for item in entry.get('requirements', [])],
                prerequisites=content.get('prerequisites', ''),
                preview=f'../assets/projects/{project_id}/preview.webp',
                download=f'../downloads/{project_id}-{entry["version"]}-{code}.zip',
            ))
        directory = output / code
        directory.mkdir()
        (directory / 'projects.json').write_text(json.dumps(projects, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        ui = locale['site']

        def localized_credits(records):
            return group_credits([(ui.get(label, label), notice) for label, notice in records])

        project_credits = {}
        for project in projects:
            records = project_records[project['id']]
            project_credits[project['id']] = dict(
                content=localized_credits(records['content']),
                illustration=localized_credits(records['illustration']),
                assets=group_credits(records['assets']),
            )

        context = dict(language=code, locale=locale, ui=ui, languages=languages,
                       year=date.today().year, projects=projects, css_versions=css_versions,
                       shared_credits=localized_credits(shared_records),
                       project_credits=project_credits)
        remaining = format(max(0, 1_000_000 - len(metadata)), ',').replace(',', locale['site']['number_separator'])
        write('catalogue.html.j2', directory / 'index.html', **context, page_file='index.html', page_title='',
              remaining=remaining,
              levels=[dict(id=level, icon=icon, label=locale['levels'][level]) for level, icon in LEVELS],
              available_levels={project['level'] for project in projects})
        for filename, label in [('about', 'about'), ('getting-started', 'getting_started'),
                                ('credits', 'credits'), ('catalogue', 'full_list')]:
            markdown_path = root / 'web' / 'pages' / code / f'{filename}.md'
            if markdown_path.is_file():
                write('markdown.html.j2', directory / f'{filename}.html', **context,
                      page_file=f'{filename}.html', page_title=ui[label],
                      page_content=Markup(MarkdownIt('commonmark').render(
                          read_markdown(markdown_path))))
                continue
            template = {'credits': 'credits.html.j2', 'catalogue': 'project-list.html.j2'}.get(
                filename, f'{code}/{filename}.html.j2')
            write(template, directory / f'{filename}.html', **context,
                  page_file=f'{filename}.html', page_title=locale['site'][label])
    print(f'Created website in {root / "dist"} ({", ".join(codes)})')

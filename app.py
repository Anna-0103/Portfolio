"""Run with: py -m streamlit run app.py"""
import html
import mimetypes
import streamlit as st
import streamlit.components.v1 as components
from catalog import load_projects, project_file, category_options, filter_projects
from theme import portfolio_styles

st.set_page_config(page_title='Anna Geckeler | AI Portfolio', page_icon='✦', layout='wide', initial_sidebar_state='collapsed')
st.markdown(portfolio_styles(), unsafe_allow_html=True)

try:
    projects = load_projects()
except (ValueError, OSError) as exc:
    st.error(f'Project content could not be loaded: {exc}')
    st.stop()


def tags(values):
    st.markdown(''.join(f'<span class="tag">{html.escape(v)}</span>' for v in values), unsafe_allow_html=True)


def go(project_id):
    st.query_params['project'] = project_id
    st.rerun()


def card(project):
    with st.container(border=False, key='project_card_' + project['id']):
        introductory = project['category'] == 'Introductory project'
        category_label = '' if introductory else ' / ' + html.escape(project['category'].upper())
        st.markdown(f'<p class="case-number">CASE {project["order"]:02d}{category_label}</p>', unsafe_allow_html=True)
        if introductory:
            st.markdown('<span class="intro-badge">Introductory project</span>', unsafe_allow_html=True)
        st.subheader(project['title'])
        st.write(project['summary'])
        tags(project['tools'][:3])
        if st.button('Explore project →', key='open_' + project['id'], use_container_width=True):
            go(project['id'])


def detail(project):
    if st.button('← All projects'):
        st.query_params.clear()
        st.rerun()
    st.caption(f'CASE {project["order"]:02d} · {project["category"]}')
    if project['status'] != 'Submitted case':
        st.caption(project['status'])
    st.title(project['title'])
    st.write(project['summary'])
    tags(project['tools'])
    if project['links']:
        columns = st.columns(min(len(project['links']), 3))
        for i, link in enumerate(project['links']):
            columns[i % len(columns)].link_button(link['label'], link['url'], use_container_width=True)
        st.caption('External apps are hosted separately and may need time to wake up. Reports remain available below.')
    story, outputs = st.tabs(['The case', 'Reports & outputs'])
    with story:
        for section in project['sections']:
            st.subheader(section['heading'])
            st.markdown(section['body'])
        if project.get('evidence_note'):
            st.info(project['evidence_note'])
    with outputs:
        artifacts = project['artifacts']
        if not artifacts:
            st.info('Open the linked repository for the project source.')
        else:
            index = st.selectbox('Choose an output', range(len(artifacts)), format_func=lambda i: artifacts[i]['label'])
            artifact = artifacts[index]
            path = project_file(project, artifact['path'])
            st.download_button('Download ' + artifact['label'], path.read_bytes(), file_name=path.name,
                               mime=mimetypes.guess_type(path.name)[0] or 'application/octet-stream')
            if path.suffix.lower() == '.html':
                components.html(path.read_text(encoding='utf-8'), height=760, scrolling=True)
            elif artifact.get('preview'):
                st.image(str(project_file(project, artifact['preview'])), use_container_width=True)
                st.caption('First-page preview. Download the report to read every page.')
            elif path.suffix.lower() in {'.png', '.jpg', '.jpeg'}:
                st.image(str(path), use_container_width=True)
            elif path.suffix.lower() == '.csv':
                import csv
                with path.open(encoding='utf-8-sig', newline='') as source:
                    rows = list(csv.DictReader(source))
                st.dataframe(rows[:100], use_container_width=True)
                st.caption(f'{len(rows):,} rows in the download; displaying up to 100.')
            elif path.suffix.lower() in {'.md', '.txt'}:
                st.markdown(path.read_text(encoding='utf-8'))


selected = st.query_params.get('project')
if selected:
    project = next((p for p in projects if p['id'] == selected), None)
    if project:
        detail(project)
    else:
        st.warning('This project was not found. Return to the portfolio to choose a case.')
        if st.button('Return to portfolio'):
            st.query_params.clear()
            st.rerun()
else:
    st.markdown('''<section class="hero" aria-label="About Anna">
    <div class="eyebrow">Anna Geckeler / AI in Accounting and Business</div>
    <h1>Learning by building.<br>Exploring AI in practice.</h1>
    <p>This portfolio brings together my work in AI in Accounting and Business:
    practical applications, reusable workflows, and research into how AI behaves.</p>
    <p>I explore how AI can help answer business questions, where its outputs need checking,
    and what it takes to turn an idea into something useful. Each case shares the approach,
    the documented results, and the lessons behind the work.</p>
    <a class="explore" href="#portfolio" target="_self">Explore my projects ↓</a>
    </section>''', unsafe_allow_html=True)
    st.markdown('''<section id="portfolio" class="portfolio-heading">
    <h2>The portfolio</h2>
    <p>Explore the cases by theme, or follow the collection from the introductory project onward.</p>
    </section>''', unsafe_allow_html=True)
    category = st.pills('Browse by theme', category_options(projects), default='All projects', key='category') or 'All projects'
    query = st.text_input('Search projects', placeholder='Search a project, topic or tool…', key='search')
    shown = filter_projects(projects, query=query, category=category)
    st.caption(f'{len(shown)} of {len(projects)} cases')
    if not shown:
        st.info('No projects match. Try another search or category.')
    with st.container(key='project_grid'):
        for project in shown:
            card(project)

st.divider()
st.caption('Anna Geckeler · AI in Accounting and Business · Built with Streamlit')

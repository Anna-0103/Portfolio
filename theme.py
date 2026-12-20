"""One palette for Streamlit's widgets and the portfolio's custom styling.

Edit .streamlit/config.toml, rather than individual pages, to change colours.
Derived shades use those same four theme colours.
"""
import re
import tomllib
from pathlib import Path

THEME_PATH = Path(__file__).resolve().parent / '.streamlit' / 'config.toml'


def load_palette(path=THEME_PATH):
    theme = tomllib.loads(path.read_text(encoding='utf-8'))['theme']
    palette = {key: theme[key] for key in (
        'primaryColor', 'backgroundColor', 'secondaryBackgroundColor', 'textColor'
    )}
    if not all(re.fullmatch(r'#[0-9a-fA-F]{6}', colour) for colour in palette.values()):
        raise ValueError('Use six-digit hex colours in .streamlit/config.toml.')
    return palette


def portfolio_styles():
    colours = load_palette()
    css = '''<style>
    :root {
      --portfolio-accent: PRIMARY;
      --portfolio-bg: BACKGROUND;
      --portfolio-surface: SURFACE;
      --portfolio-ink: INK;
      --portfolio-muted: color-mix(in srgb, INK 72%, BACKGROUND);
      --portfolio-border: color-mix(in srgb, INK 20%, BACKGROUND);
      --portfolio-tag: color-mix(in srgb, INK 8%, BACKGROUND);
      --portfolio-card: color-mix(in srgb, INK 12%, SURFACE);
      --portfolio-card-border: color-mix(in srgb, INK 38%, BACKGROUND);
    }
    .block-container {max-width:1180px;padding-top:5.5rem;padding-bottom:3rem;}
    h1,h2,h3 {letter-spacing:-.035em;}
    h1 {font-size:clamp(2.4rem,5vw,4.4rem)!important;line-height:1.08!important;}
    .hero {background:var(--portfolio-ink);color:var(--portfolio-bg);
      border-radius:24px;padding:clamp(1.5rem,5vw,4rem);margin-bottom:2.5rem;}
    .hero h1 {color:var(--portfolio-bg);margin-top:.7rem;max-width:850px;}
    .hero p {max-width:720px;font-size:1.1rem;line-height:1.75;color:var(--portfolio-bg);}
    .hero .eyebrow {color:var(--portfolio-bg);font-size:.78rem;
      font-weight:600;letter-spacing:.16em;text-transform:uppercase;opacity:.8;}
    .hero a.explore {display:inline-block;margin-top:1rem;padding:.8rem 1.15rem;
      color:var(--portfolio-ink);background:var(--portfolio-bg);border-radius:8px;
      text-decoration:none;font-size:.95rem;font-weight:650;}
    .hero a.explore:hover {background:var(--portfolio-surface);}
    .hero a.explore:focus-visible {outline:3px solid var(--portfolio-accent);outline-offset:4px;}
    .tag {display:inline-block;background:var(--portfolio-tag);color:var(--portfolio-ink);
      border-radius:20px;padding:4px 11px;margin:0 5px 6px 0;font-size:.78rem;}
    .intro-badge {display:inline-block;color:var(--portfolio-accent);font-size:.8rem;
      font-weight:650;margin-bottom:.5rem;}
    .case-number {font-size:.76rem;color:var(--portfolio-muted);font-weight:650;
      letter-spacing:.09em;}
    [data-testid="stVerticalBlockBorderWrapper"] {border-radius:16px;}
    [data-testid="stVerticalBlockBorderWrapper"] > div {
      border-color:var(--portfolio-border)!important;}
    .st-key-project_grid {
      display:grid!important;
      grid-template-columns:repeat(3,minmax(0,1fr));
      grid-auto-rows:1fr;
      gap:1rem;
      align-items:stretch;
    }
    .st-key-project_grid > div {
      min-width:0;
      height:100%;
      display:flex;
      flex-direction:column;
    }
    [class*="st-key-project_card_"] {
      height:100%;
      box-sizing:border-box;
      display:flex;
      flex-direction:column;
      flex:1;
      background:var(--portfolio-card);
      border:1px solid var(--portfolio-card-border)!important;
      border-top:4px solid var(--portfolio-ink)!important;
      border-radius:14px;
      padding:1.2rem;
      box-shadow:0 4px 14px color-mix(in srgb, INK 8%, transparent);
    }
    [class*="st-key-project_card_"] > div:last-child {
      margin-top:auto;
    }
    [class*="st-key-project_card_"] .tag {
      background:var(--portfolio-surface);
      border:1px solid var(--portfolio-card-border);
    }
    [class*="st-key-project_card_"] button {
      background:var(--portfolio-ink);
      color:var(--portfolio-bg);
      border:1px solid var(--portfolio-ink);
    }
    [class*="st-key-project_card_"] button:hover {
      background:var(--portfolio-accent);
      color:var(--portfolio-surface);
      border-color:var(--portfolio-accent);
    }
    [class*="st-key-project_card_"] button:focus-visible {
      outline:3px solid var(--portfolio-accent);
      outline-offset:3px;
    }
    .portfolio-heading {scroll-margin-top:5rem;}
    .portfolio-heading h2 {margin-bottom:.4rem;}
    .portfolio-heading p {color:var(--portfolio-muted);max-width:680px;line-height:1.65;}
    @media (max-width:1100px) {
      .st-key-project_grid {grid-template-columns:repeat(2,minmax(0,1fr));}
    }
    @media (max-width:640px) {
      .st-key-project_grid {grid-template-columns:minmax(0,1fr);}
      .hero {border-radius:16px;}
      .hero p {font-size:1rem;}
    }
    </style>'''
    for token, key in [('PRIMARY', 'primaryColor'), ('BACKGROUND', 'backgroundColor'),
                       ('SURFACE', 'secondaryBackgroundColor'), ('INK', 'textColor')]:
        css = css.replace(token, colours[key])
    return css

#!/usr/bin/env python3
"""Build the clean handoff for Frantz (overlevering).

Copies only the final design system, the portal prototype and the research,
removes internal notes and personal info, and makes a zip.

Run from the repo root:
    python3 scripts/build-overlevering.py
Output (default): ../Frantz/0-til-kunden/frantz-overlevering/ and frantz-overlevering.zip
Re-run it after every change. It deletes and rebuilds the output folder each time.
"""
import os
import re
import shutil
import sys
import zipfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIENT = os.path.normpath(os.path.join(REPO, '..', 'Frantz'))
OUT_PARENT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(CLIENT, '0-til-kunden')
NAME = 'frantz-overlevering'
OUT = os.path.join(OUT_PARENT, NAME)
PROTO = os.path.join(OUT, 'prototype')
RESEARCH = os.path.join(OUT, 'research')
DOCS_SRC = os.path.join(REPO, 'overlevering')  # guide, decisions and developer notes

# What goes into prototype/
TOP_FILES = ['index.html', 'style-guide.html', 'component-library.html', 'kom-i-gang.html',
             'portal-redesign.html', 'losninger.html', 'frantz-ds.css']
TOP_DIRS = ['tokens', 'styles', 'components', 'assets', 'portal']

# Old versions and internal pages. Not handed over.
DROP = {
    'portal/ny-kampanje-v2.html',
    'portal/ny-kampanje-alternativ.html',
    'portal/ny-kampanje-samlet.html',
    'portal/kampanjer-tavle.html',
    'portal/kampanje-designreview.html',
}

# Research already shared with Frantz (from the client folder)
RESEARCH_FILES = {
    'frantz-research-overview.html': 'kundereiser-og-research.html',
    # The detailed findings deck is left out (Sona, 30.11). The short summary comes from
    # overlevering/research/kort-oppsummering.html: the version shown in the meeting
    # (the shared online copy, without speaker notes).
}

# Text replacements, applied to every text file. Order matters.
REPLACE = [
    # Demo company
    (r'Kampanjeportalen for Vokser AS', 'Kampanjeportalen for Nordlys Rekruttering AS'),
    (r'Vokser AS', 'Nordlys Rekruttering AS'),
    (r'>vokser<', '>nordlys<'),
    (r'&gt;vokser&lt;', '&gt;nordlys&lt;'),
    (r'VOKSER\.NO', 'NORDLYSREKRUTTERING.NO'),
    # Agency name in client-facing text
    (r'Forslag fra Vokser\.', 'Forslag fra designarbeidet.'),
    (r'Forslagene er Vokser sine\.', 'Forslagene kommer fra designarbeidet.'),
    (r' · Frantz × Vokser · ', ' · Frantz · '),
    (r'Oktober 2026 · Vokser', 'Oktober 2026'),
    (r'Jamie-transkripsjonene', 'intervjuopptakene'),
    # Interviewed customers' firm
    (r'2 av 5 brukere er fra Whydentify, som eier 44,3 % av Frantz',
     '2 av 5 brukere er fra et selskap som er medeier i Frantz'),
    (r'\bWhydentify\b', 'et medeierselskap'),
    # Names in code comments
    (r'\b(?:Tore and Nicholas|Tore and Nicolas|Nicolas and Tore|Nicholas and Tore)\b', 'Frantz'),
    (r"\bTore's mail\b", "Frantz's mail"),
    (r'\b(?:Nicholas|Nicolas|Kenneth|Tore)\b', 'Frantz'),
    (r"\bSona['’]s\b", "the designer's"),
    (r'\bagreed with Sona\b', 'agreed in design'),
    (r'\bSona\b', 'design'),
]

# If any of these are still in the output, the build fails.
FORBIDDEN = re.compile(
    r'vokser|shyamsukha|\bSona\b|\bJamie\b|\bMarius\b|Håvard|Lars Martin|\bss@|atelier|claude\.ai',
    re.I)

TEXT_EXT = ('.html', '.css', '.js', '.md', '.json', '.txt', '.svg')


def copy_tree(src, dst, rel_root):
    for d, _, files in os.walk(src):
        for f in files:
            if f.startswith('.'):
                continue
            s = os.path.join(d, f)
            rel = os.path.relpath(s, REPO).replace(os.sep, '/')
            if rel in DROP:
                continue
            t = os.path.join(dst, os.path.relpath(s, src))
            os.makedirs(os.path.dirname(t), exist_ok=True)
            shutil.copy2(s, t)


def clean_text(text):
    for pat, rep in REPLACE:
        text = re.sub(pat, rep, text)
    return text


def page_fixes(path, text):
    """Remove links to pages that are not handed over."""
    name = os.path.basename(path)
    if name == 'portal-redesign.html':
        text = re.sub(r'<a class="link" href="portal/ny-kampanje-alternativ\.html[^"]*">ny-kampanje-alternativ\.html</a>', '', text)
        text = text.replace(' og den gamle samlesiden for Ny kampanje', '')
        text = text.replace(' <code>ny-kampanje-v2.html</code> sender deg videre til hovedflyten.', '')
    if name == 'kort-oppsummering.html':
        text = text.replace('../2-research/intervjunotater/innsikt-oppsummering.html', 'alle-funn.html')
        text = text.replace('https://claude.ai/artifact/1DW5iGVGvMtbAL1bNLV8hV#/innsikt', 'alle-funn.html')
    if name == 'losninger.html':
        text = re.sub(r"\n\s*alternativ: \['Alternativ til brukertest', 'portal/ny-kampanje-alternativ\.html'\],", '', text)
        text = text.replace("['ny', 'alternativ', 'stillinger']", "['ny', 'stillinger']")
    return text


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(PROTO)
    os.makedirs(RESEARCH)

    for f in TOP_FILES:
        shutil.copy2(os.path.join(REPO, f), os.path.join(PROTO, f))
    for d in TOP_DIRS:
        copy_tree(os.path.join(REPO, d), os.path.join(PROTO, d), d)

    for src, dst in RESEARCH_FILES.items():
        shutil.copy2(os.path.join(CLIENT, '0-til-kunden', src), os.path.join(RESEARCH, dst))
    # All 42 findings with screenshots (the short summary links to it)
    notes = os.path.join(CLIENT, '2-research', 'intervjunotater')
    shutil.copy2(os.path.join(notes, 'innsikt-oppsummering.html'), os.path.join(RESEARCH, 'alle-funn.html'))
    shutil.copytree(os.path.join(notes, 'innsikt-skjermbilder'), os.path.join(RESEARCH, 'innsikt-skjermbilder'),
                    ignore=shutil.ignore_patterns('.*'))

    # Guide, decisions and developer notes
    shutil.copy2(os.path.join(DOCS_SRC, 'research', 'kort-oppsummering.html'),
                 os.path.join(RESEARCH, 'kort-oppsummering.html'))
    for f in os.listdir(DOCS_SRC):
        if f.startswith('.') or os.path.isdir(os.path.join(DOCS_SRC, f)):
            continue
        target = os.path.join(PROTO, 'README.md') if f == 'README-prototype.md' else os.path.join(OUT, f)
        shutil.copy2(os.path.join(DOCS_SRC, f), target)

    # Clean every text file, then check it
    problems = []
    for d, _, files in os.walk(OUT):
        for f in files:
            p = os.path.join(d, f)
            if not f.endswith(TEXT_EXT):
                continue
            with open(p, encoding='utf-8', errors='surrogateescape') as fh:
                text = fh.read()
            new = page_fixes(p, clean_text(text))
            if new != text:
                with open(p, 'w', encoding='utf-8', errors='surrogateescape') as fh:
                    fh.write(new)
            for m in FORBIDDEN.finditer(new):
                problems.append(f'{os.path.relpath(p, OUT)}: «{new[max(0, m.start()-40):m.end()+40]}»')

    # Links to dropped pages
    for d, _, files in os.walk(PROTO):
        for f in files:
            if f.endswith(('.html', '.js')):
                t = open(os.path.join(d, f), encoding='utf-8', errors='ignore').read()
                for gone in DROP:
                    if os.path.basename(gone) in t:
                        problems.append(f'{os.path.relpath(os.path.join(d, f), OUT)}: links to {gone}')

    if problems:
        print('Personal or internal info left:')
        print('\n'.join(problems[:50]))
        sys.exit(1)

    zip_path = OUT + '.zip'
    if os.path.exists(zip_path):
        os.remove(zip_path)
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for d, _, files in os.walk(OUT):
            for f in files:
                p = os.path.join(d, f)
                z.write(p, os.path.relpath(p, OUT_PARENT))
    print(f'OK: {OUT}')
    print(f'Zip: {zip_path} ({os.path.getsize(zip_path) / 1e6:.1f} MB)')


if __name__ == '__main__':
    main()

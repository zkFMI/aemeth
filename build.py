"""Build the zero-base bilingual, dependency-free æmeth site for GitHub Pages.

python3 build.py                  -> public/  (English at /, Japanese at /ja/)
WORDMARK=Æmeth python3 build.py   -> same, with the capital ligature wordmark
"""
from pathlib import Path
from html import escape
import os
import shutil

ROOT = Path(__file__).parent
OUT = ROOT / 'public'
BASE = (os.environ.get('SITE_URL') or 'https://aemeth.fi').rstrip('/')
WORDMARK = os.environ.get('WORDMARK', 'æmeth')
ZK = 'https://zkfmi.com/'
AETHEL = 'https://aethel.fi/'
GITHUB = 'https://github.com/zkFMI'
PLAUSIBLE = '''<!-- Privacy-friendly analytics by Plausible -->
<script async src="https://plausible.io/js/pa-wR0UNT6uwXVW4gCa_o6hy.js"></script>
<script>
  window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};
  plausible.init()
</script>'''
GLYPH_HERO = (ROOT / 'brand' / ('ae-upper-italic.path' if WORDMARK[0] == 'Æ' else 'ae-lower-italic.path')).read_text().strip()


def wm(cls=''):
    lig, rest = WORDMARK[0], WORDMARK[1:]
    uc = ' uc' if lig == 'Æ' else ''
    return f'<span class="wm{uc}{(" " + cls) if cls else ""}"><span class="ae">{lig}</span>{rest}</span>'


def phr(s):
    return escape(s).replace('||', '<br>').replace('|', '<wbr>').replace('~', '&nbsp;')


COPY = {
 'en': {
  'title': f'{WORDMARK} · Financial Infrastructure Studio',
  'description': f'{WORDMARK} develops modular financial market infrastructure (zkFMI) and payment-stream receivable software (Aethel). Open-source core modules, research-stage, no protocol token required.',
  'nav': [('pillars', 'Products'), ('principle', 'Why æmeth'), ('engage', 'Pilots')],
  'nav_ext': [('zkFMI', ZK), ('Aethel', AETHEL)],
  'eyebrow': f'{WORDMARK} · Financial Infrastructure Studio · aemeth.fi',
  'h1': 'Settlement proceeds when the required checks pass.',
  'lede': f'{WORDMARK} builds open-source financial market infrastructure (zkFMI) and payment-stream receivable software (Aethel) for participant-controlled deployments.',
  'cta': 'Explore zkFMI', 'cta_href': ZK,
  'cta2': 'Pilot with us', 'cta2_href': '#engage',
  'hero_note': ['Self-Controlled Keys', 'Hybrid PQC', 'Open Source', 'No Protocol Token'],
  'glyph_cap': f'{WORDMARK[0]} · the letter that must stay',

  'pil_eb': 'Two Products',
  'pil_h2': 'Two core systems for private market infrastructure and receivables.',
  'pil_p': 'Use standalone or together. Authoritative assets and signing keys stay under participant control.',
  'pillars': [
   ('01 · Modular Financial Market Infrastructure', 'zkFMI', 'Core open-source FMI modules for atomic DvP, cross-ledger PvP libraries, decentralized CCP clearing, privacy-preserving eligibility (DeKYX), and proof-carrying instructions (zkPI).', 'Explore zkfmi.com', ZK, ''),
   ('02 · Payment-Stream Receivables', 'Aethel', 'Models signed payment streams with accrued/paid tracking, fractional units, configurable loss layers, credit guarantees, and secondary transfer handoffs.', 'Explore aethel.fi', AETHEL, 'aleph'),
  ],

  'pr_eb': 'Why "æmeth"',
  'pr_h2': 'One letter separates truth from a full stop.',
  'quote': 'In Prague folklore, אמת (emeth, "truth") awakens the golem; erase the first letter and מת (met, "death") remains: still clay.',
  'name_p': f'In {WORDMARK} (historically Aemeth), verification is that first letter. State advances only when required proofs and receipts verify; if any check fails, it halts.',
  'laws': [
   ('Participant-controlled assets', 'Authoritative balances and asset-signing keys remain with participants and their chosen rails.'),
   ('No hardware enclaves required', 'Commitments, zero-knowledge proofs, and MP-SPDZ protect selected data without requiring SGX or TDX.'),
   ('Hybrid post-quantum support', 'Supported deployments pair Ed25519 with ML-DSA-65 and X25519 with ML-KEM-768 alongside classical paths.'),
  ],
  'src': [('Golem legend, Jewish Museum Berlin', 'https://www.jmberlin.de/en/golem-language-dada'), ('Sigillum Dei Aemeth, Sloane MS 3188', 'https://www.esotericarchives.com/dee/sl3188.htm')],
  'erase': 'Erase the first letter', 'restore': 'Restore the letter',
  'state_on': 'Checks verified · Ready to proceed', 'state_off': 'Check missing · Halted',

  'eng_eb': 'Work With Us',
  'eng_h2': 'Start with a controlled sandbox pilot.',
  'eng_p': 'For banks, corporate treasuries, PSPs, insurers, and custodians.',
  'tracks': [
   ('Pilot 01 · Market Infrastructure', 'zkFMI Infrastructure Pilot', 'Evaluate atomic DvP, PvP, and DeCCP clearing, or run a 60-day USDC/EURC netting sandbox pilot.', 'View Pilots on zkfmi.com', ZK + '#pilot'),
   ('Pilot 02 · Payment-Stream Receivables', 'Aethel Stream & Structuring Pilot', 'Evaluate stream registration, fractional units, loss layers, and settlement rail adapters in a sandbox.', 'View Pilot on aethel.fi', AETHEL + '#pilot'),
  ],
  'gate_h3': 'Research Status & Audits',
  'gate_p': 'Research software for controlled evaluation; do not use real assets. Independent production-security audits are pending, and live deployment requires legal and operational review.',
  'eng_a': 'Explore zkFMI Pilots', 'eng_b': 'View on GitHub',

  'f_tag': f'{WORDMARK} (Aemeth) · Financial Infrastructure Studio',
  'f_note': f'{WORDMARK} builds zkFMI and Aethel. Open-source core modules; see each repository for licensing. No protocol token required.',
  'skip': 'Skip to content', 'lang': '日本語', 'lang_href': 'ja/', 'lang_code': 'ja', 'navlabel': 'Main',
 },
 'ja': {
  'title': f'{WORDMARK} · 次世代の金融インフラ開発スタジオ',
  'description': f'{WORDMARK}（エメス）は、モジュール型金融市場インフラ「zkFMI」と継続支払ストリーム債権基盤「Aethel」を開発するソフトウェアスタジオです。',
  'nav': [('pillars', 'プロダクト'), ('principle', '名前の由来'), ('engage', 'パイロット導入')],
  'nav_ext': [('zkFMI', ZK + 'ja/'), ('Aethel', AETHEL + 'ja/')],
  'eyebrow': f'{WORDMARK} · 金融インフラ開発スタジオ · aemeth.fi',
  'h1': '必要な検証を|通過したときに、||決済が進む。',
  'lede': f'{WORDMARK}（エメス）は、|参加者自身が|管理する|運用構成向けに、|金融市場インフラ（zkFMI）と|継続支払ストリーム債権基盤（Aethel）を|開発しています。',
  'cta': 'zkFMI を見る', 'cta_href': ZK + 'ja/',
  'cta2': 'パイロット導入', 'cta2_href': '#engage',
  'hero_note': ['参加者による鍵管理', 'ハイブリッド耐量子対応', 'オープンソース', '独自トークン不要'],
  'glyph_cap': f'{WORDMARK[0]} · 消してはいけない先頭の一文字',

  'pil_eb': '2つのプロダクト',
  'pil_h2': '金融市場インフラと|債権を支える、|2~つの基盤。',
  'pil_p': '単体でも連携でも構成でき、資産の正本と資産移転鍵は参加者の管理下に残ります。',
  'pillars': [
   ('01 · モジュール型金融市場インフラ', 'zkFMI', '単一台帳 DvP、アダプタ署名 PvP ライブラリ、分散型中央清算（DeCCP）、秘匿適格性確認（DeKYX）、証明付き支払指図（zkPI）を提供します。', 'zkfmi.com を見る', ZK + 'ja/', ''),
   ('02 · 継続支払ストリーム債権', 'Aethel', '署名済み支払ストリームの発生額・支払済額を管理し、小口化・損失負担区分・信用保証・二次譲渡申請の検証に対応します。', 'aethel.fi を見る', AETHEL + 'ja/', 'aleph'),
  ],

  'pr_eb': '「æmeth」の由来',
  'pr_h2': '一文字の証明が、|決済を動かし、|暴走を止める。',
  'quote': 'プラハの伝承では「אמת（真理）」と刻むと動き出し、先頭の一文字を消すと「מת（死）」となって止まります。',
  'name_p': 'Aemeth の先頭を合字「æ」で表した社名はこの原則に由来します。必要な証明と決済証跡が揃うときだけ状態が進み、欠ければ停止します。',
  'laws': [
   ('参加者が資産と鍵を管理', '資産残高の正本と資産移転用の署名鍵は、参加者と選択した決済基盤に残ります。'),
   ('TEE を必須としない保護設計', 'コミットメント・ゼロ知識証明・MP-SPDZ により、SGX/TDX に依存せず対象情報を保護します。'),
   ('ハイブリッド耐量子暗号に対応', '対応構成では Ed25519 + ML-DSA-65 と X25519 + ML-KEM-768 を従来方式と組み合わせて利用できます。'),
  ],
  'src': [('ゴーレム伝説（ベルリン・ユダヤ博物館）', 'https://www.jmberlin.de/en/golem-language-dada'), ('Sigillum Dei Aemeth, Sloane MS 3188', 'https://www.esotericarchives.com/dee/sl3188.htm')],
  'erase': '先頭の一文字を消す', 'restore': '一文字を戻す',
  'state_on': '検証通過 · 実行可能', 'state_off': '検証不足 · 停止',

  'eng_eb': 'パイロット導入',
  'eng_h2': '管理された|検証環境から始める、|2~つのパイロット。',
  'eng_p': '銀行、事業会社財務、PSP、信用保険・保証会社、カストディアン向け。',
  'tracks': [
   ('Pilot 01 · 金融市場インフラ', 'zkFMI~インフラ検証|パイロット', '同時受渡 DvP・PvP・DeCCP 清算の検証、または USDC・EURC の 60 日間ネッティング検証を選べます。', 'zkfmi.com でパイロットを見る', ZK + 'ja/#pilot'),
   ('Pilot 02 · ストリーム債権構造化', 'Aethel~ストリーム債権|検証', 'ストリーム登録、小口化・損失区分、保証・決済レール連携をテスト環境で検証します。', 'aethel.fi でパイロットを見る', AETHEL + 'ja/#pilot'),
  ],
  'gate_h3': '研究段階・|監査方針',
  'gate_p': '検証環境向けの研究段階のソフトウェアです。実資産を投入しないでください。本番利用に向けた独立セキュリティ監査は未完了であり、導入には法域ごとの法的・運用評価が必要です。',
  'eng_a': 'zkFMI パイロット案内', 'eng_b': 'GitHub を見る',

  'f_tag': f'{WORDMARK}（エメス）· 金融インフラ開発スタジオ',
  'f_note': f'{WORDMARK} は zkFMI と Aethel を開発しています。中核モジュールはオープンソース（条件は各リポジトリ参照）。独自トークン不要。',
  'skip': '本文へ移動', 'lang': 'EN', 'lang_href': '../', 'lang_code': 'en', 'navlabel': 'メイン',
 },
}


def render(lang):
    d = COPY[lang]
    ja = lang == 'ja'
    p = '../' if ja else './'
    path = '/ja/' if ja else '/'
    nav = ''.join(f'<a href="#{k}">{escape(v)}</a>' for k, v in d['nav'])
    nav += ''.join(f'<a class="ext" href="{href}">{escape(lbl)} ↗</a>' for lbl, href in d['nav_ext'])
    hero_note = ''.join(f'<span>{escape(s)}</span>' for s in d['hero_note'])
    pillars = ''.join(
        f'<div class="col {cls}"><span class="kicker">{escape(k)}</span><h3>{phr(t)}</h3><p>{escape(b)}</p>'
        f'<a class="more" href="{href}">{escape(more)} <span class="arr">↗</span></a></div>'
        for k, t, b, more, href, cls in d['pillars'])
    laws = ''.join(f'<li><b>{escape(t)}</b><span>{escape(b)}</span></li>' for t, b in d['laws'])
    tracks = ''.join(
        f'<div class="track"><span class="kicker">{escape(k)}</span><h3>{phr(t)}</h3><p>{escape(b)}</p>'
        f'<a class="more" href="{href}">{escape(more)} <span class="arr">↗</span></a></div>'
        for k, t, b, more, href in d['tracks'])
    src = ' · '.join(f'<a href="{href}">{escape(t)}</a>' for t, href in d['src'])
    zk = ZK + ('ja/' if ja else '')
    aethel = AETHEL + ('ja/' if ja else '')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(d['title'])}</title>
<meta name="description" content="{escape(d['description'])}">
<link rel="canonical" href="{BASE}{path}">
<link rel="alternate" hreflang="en" href="{BASE}/">
<link rel="alternate" hreflang="ja" href="{BASE}/ja/">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:title" content="{escape(d['title'])}">
<meta property="og:description" content="{escape(d['description'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f2ea">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{p}fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}style.css">
{PLAUSIBLE}
</head>
<body>
<a class="skip" href="#main">{escape(d['skip'])}</a>
<header class="top"><div class="wrap">
<a href="{p}" aria-label="{WORDMARK} home">{wm()}</a>
<nav aria-label="{escape(d['navlabel'])}">{nav}</nav>
<a class="lang" lang="{d['lang_code']}" hreflang="{d['lang_code']}" href="{d['lang_href']}">{escape(d['lang'])}</a>
</div></header>

<main id="main">
<section class="hero"><div class="wrap">
<div>
<p class="eyebrow">{escape(d['eyebrow'])}</p>
<h1>{phr(d['h1'])}</h1>
<p class="lede">{phr(d['lede'])}</p>
<div class="actions"><a class="btn primary" href="{d['cta_href']}">{escape(d['cta'])} <span class="arr">↗</span></a><a class="btn" href="{d['cta2_href']}">{escape(d['cta2'])} <span class="arr">↓</span></a></div>
<p class="hero-note">{hero_note}</p>
</div>
<figure class="glyph" aria-hidden="true"><svg viewBox="-10 -10 120 120"><circle class="ring" cx="50" cy="50" r="58"/><path d="{GLYPH_HERO}"/></svg><figcaption>{escape(d['glyph_cap'])}</figcaption></figure>
</div></section>

<section class="section" id="pillars"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['pil_eb'])}</p><div><h2>{phr(d['pil_h2'])}</h2><p>{escape(d['pil_p'])}</p></div></div>
<div class="cols">{pillars}</div>
</div></section>

<section class="section night" id="principle"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['pr_eb'])}</p><div><h2>{phr(d['pr_h2'])}</h2></div></div>
<div class="name">
<div class="name-demo" id="letter-demo">
{wm()}
<div class="hebrew" aria-hidden="true"><span class="ae">א</span>מת</div>
<div class="state"><span class="dot"></span><span class="state-text">{escape(d['state_on'])}</span></div>
<div><button type="button" aria-pressed="false" data-erase="{escape(d['erase'])}" data-restore="{escape(d['restore'])}" data-on="{escape(d['state_on'])}" data-off="{escape(d['state_off'])}">{escape(d['erase'])}</button></div>
</div>
<div>
<p class="quote">{escape(d['quote'])}</p>
<p class="pr-copy">{escape(d['name_p'])}</p>
<ul class="laws">{laws}</ul>
<p class="src">{src}</p>
</div>
</div>
</div></section>

<section class="section" id="engage"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['eng_eb'])}</p><div><h2>{phr(d['eng_h2'])}</h2><p>{escape(d['eng_p'])}</p></div></div>
<div class="tracks">{tracks}</div>
<div class="gate">
<h3>{phr(d['gate_h3'])}</h3>
<div>
<p>{escape(d['gate_p'])}</p>
<div class="actions"><a class="btn primary" href="{zk}#pilot">{escape(d['eng_a'])} <span class="arr">↗</span></a><a class="btn" href="{GITHUB}">{escape(d['eng_b'])} <span class="arr">↗</span></a></div>
</div>
</div>
</div></section>
</main>

<footer><div class="wrap">
<div><a href="{p}" aria-label="{WORDMARK} home">{wm()}</a><p class="tag">{escape(d['f_tag'])}</p></div>
<p class="note">{escape(d['f_note'])}</p>
<div class="end"><span>© 2026 {WORDMARK}</span><a href="{zk}">zkfmi.com</a><a href="{aethel}">aethel.fi</a><a href="{GITHUB}">GitHub</a></div>
</div></footer>
<script src="{p}site.js" defer></script>
</body>
</html>
'''


def favicon():
    lig = (ROOT / 'brand' / ('ae-upper.path' if WORDMARK[0] == 'Æ' else 'ae-lower.path')).read_text().strip()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#a1301f"/>'
            f'<g transform="translate(9 9) scale(0.46)"><path d="{lig}" fill="#f6f2ea"/></g></svg>')


if __name__ == '__main__':
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / 'ja').mkdir(parents=True)
    (OUT / 'index.html').write_text(render('en'))
    (OUT / 'ja' / 'index.html').write_text(render('ja'))
    shutil.copytree(ROOT / 'static', OUT, dirs_exist_ok=True)
    (OUT / 'favicon.svg').write_text(favicon())
    (OUT / '.nojekyll').touch()
    (OUT / 'version.txt').write_text(os.environ.get('GITHUB_SHA', 'local-preview') + '\n')
    (OUT / '404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found — æmeth</title><link rel="stylesheet" href="' + BASE + '/style.css">' + PLAUSIBLE + '<main class="wrap" style="padding:6rem 0"><h1>Page not found</h1><p><a class="btn" href="' + BASE + '/">Return to æmeth</a></p></main></html>')
    (OUT / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: ' + BASE + '/sitemap.xml\n')
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join('<url><loc>' + BASE + q + '</loc></url>' for q in ('/', '/ja/')) + '</urlset>')
    print('Built æmeth zero-base (wordmark: %s) → public/' % WORDMARK)

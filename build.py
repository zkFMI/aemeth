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


COPY = {
 'en': {
  'title': f'{WORDMARK} — Proof-Gated Financial Market Infrastructure',
  'description': f'{WORDMARK} builds non-custodial, post-quantum financial market infrastructure (zkFMI) and programmable payment-stream receivables (Aethel).',
  'nav': [('pillars', 'Products'), ('principle', 'Principle'), ('engage', 'Engage')],
  'nav_ext': [('zkFMI', ZK), ('Aethel', AETHEL)],
  'eyebrow': f'{WORDMARK} · Financial Infrastructure Studio · aemeth.fi',
  'h1': 'State moves only while the proof holds.',
  'lede': f'{WORDMARK} designs non-custodial, post-quantum financial market infrastructure and institutional applications where clearing, netting, and settlement execute strictly against cryptographic proof—never custodial discretion.',
  'cta': 'Explore zkFMI', 'cta_href': ZK,
  'cta2': 'Institutional Pilots', 'cta2_href': '#engage',
  'hero_note': ['Zero Custody', 'Zero-TEE Post-Quantum', 'Open-Source Rust & Solidity', 'No Token'],
  'glyph_cap': f'{WORDMARK[0]} — the letter that has to stay',

  'pil_eb': 'Two Pillars',
  'pil_h2': 'One infrastructure engine. One flagship application.',
  'pil_p': 'Each product solves a distinct institutional layer and links cleanly without duplicating custody or state.',
  'pillars': [
   ('01 · Infrastructure Engine', 'zkFMI', 'Programmable Financial Market Infrastructure Engine. Modularizes core central-bank, CCP, and CSD settlement mechanics (DvP Models 1–3, multilateral netting, margin, default waterfalls) into a Zero-TEE, post-quantum engine—starting commercially with Non-Custodial, Zero-TVL Multilateral Stablecoin Settlement (USDC/EURC) across institutional vaults.', 'Explore zkfmi.com', ZK, ''),
   ('02 · Receivables Application', 'Aethel', 'Programmable Payment-Stream Receivables. Separates origination, credit underwriting, confidential guarantees, funding, and servicing across independent regulated providers under scoped cryptographic authority—settling across EVM stablecoins, zkFMI, or attested bank rails without holding cash.', 'Explore aethel.fi', AETHEL, 'aleph'),
  ],

  'pr_eb': 'The Principle',
  'pr_h2': 'A letter that makes the state machine move.',
  'quote': 'Write אמת (truth) on the clay and the golem walks. Erase the first letter and מת remains: frozen.',
  'name_p': f'{WORDMARK} encodes that invariant into market infrastructure. A cryptographic proof is the first letter: while it verifies, obligations clear and settle; remove it and state cannot move, regardless of operator consensus. The historical spelling Aemeth appears in John Dee’s Sigillum Dei Aemeth; æ writes the ligature as one mark.',
  'laws': [
   ('Non-Custodial by Construction', 'Zero client signing keys, zero omnibus accounts, and zero pooled smart-contract TVL.'),
   ('Confidentiality Without Hardware Trust', 'Distributed MPC and zero-knowledge proofs—never single-vendor TEE hardware enclaves.'),
   ('Post-Quantum Permanence', 'Hybrid NIST FIPS post-quantum signatures, key exchange, and hash-based proofs across every boundary.'),
  ],
  'src': [('Golem legend, Jewish Museum Berlin', 'https://www.jmberlin.de/en/golem-from-mysticism-to-minecraft'), ('Sigillum Dei Aemeth, Sloane MS 3188', 'https://www.esotericarchives.com/dee/sl3188.htm')],
  'erase': 'Erase the letter', 'restore': 'Write it back',
  'state_on': 'proof holds · state may move', 'state_off': 'no proof · state frozen',

  'eng_eb': 'Institutional Engagement',
  'eng_h2': 'Two zero-capital-risk evaluation tracks.',
  'eng_p': 'Structured for regulated custodians, commodity and corporate treasuries, EEA payment service providers, and market infrastructure teams.',
  'tracks': [
   ('Track A · Multilateral Settlement', '60-Day Zero-Capital-Risk Netting Pilot', '30-day anonymized historical liquidity compression diagnostic followed by a 30-day testnet vault dry-run across Taurus, Sygnum, Fireblocks, or Safe.', 'View 60-Day Pilot on zkfmi.com', ZK + 'pilot.html'),
   ('Track B · Receivables & Credit', 'Multi-Provider Receivables PoC', 'Evaluate separated origination, credit underwriting, confidential guarantee cover, and pluggable settlement rails with your own role keys.', 'View PoC on aethel.fi', AETHEL + '#pilot'),
  ],
  'gate_h3': 'Governance, Custody & Pre-Production Audit Gate',
  'gate_p': 'Released as open-source Rust and Solidity with no protocol token and zero custody of client funds or signing keys. Production routing of live client capital is strictly gated on independent third-party smart-contract and cryptographic audits, HSM key-management integration, and jurisdiction-specific legal finality sign-off. All 60-day institutional pilots execute exclusively on anonymized historical datasets and non-custodial testnet vaults with zero live capital exposure.',
  'eng_a': '60-Day Pilot Guide', 'eng_b': 'GitHub Organization',

  'f_tag': f'{WORDMARK} (Aemeth) · Financial Infrastructure Studio',
  'f_note': f'{WORDMARK} develops zkFMI (infrastructure engine) and Aethel (programmable receivables). Zero custody, no protocol token.',
  'skip': 'Skip to content', 'lang': '日本語', 'lang_href': 'ja/', 'lang_code': 'ja', 'navlabel': 'Main',
 },
 'ja': {
  'title': f'{WORDMARK} — 暗号証明で確定する金融市場インフラ',
  'description': f'{WORDMARK}（Aemeth）は、非カストディ・耐量子対応の金融市場インフラ基盤（zkFMI）と、支払ストリーム債権アプリケーション（Aethel）を開発しています。',
  'nav': [('pillars', 'プロダクト'), ('principle', '設計原理'), ('engage', '共同実証')],
  'nav_ext': [('zkFMI', ZK + 'ja/'), ('Aethel', AETHEL + 'ja/')],
  'eyebrow': f'{WORDMARK} · 金融市場インフラ開発スタジオ · aemeth.fi',
  'h1': '証明が成り立つ間だけ、状態が動く。',
  'lede': f'{WORDMARK}は、顧客資金や秘密鍵を一切預からず、清算・ネッティング・決済のすべての状態遷移を暗号証明のみによって確定する耐量子金融市場インフラおよび機関向けアプリケーションを開発しています。',
  'cta': 'zkFMI を見る', 'cta_href': ZK + 'ja/',
  'cta2': '共同実証について', 'cta2_href': '#engage',
  'hero_note': ['非カストディ', 'Zero-TEE・耐量子', 'Rust & Solidity', 'トークンなし'],
  'glyph_cap': f'{WORDMARK[0]} — 消してはいけない一文字',

  'pil_eb': '二つの柱',
  'pil_h2': '一つの基盤エンジン。一つの旗艦アプリケーション。',
  'pil_p': 'インフラ層と業務アプリケーション層を明確に分離し、カストディや正本状態を重複させずに連携します。',
  'pillars': [
   ('01 · 金融市場インフラ基盤', 'zkFMI', 'プログラマブル金融市場インフラ（FMI）エンジン。日銀ネット・JSCC・ほふりに相当する伝統的市場機構（DvP 1〜3、多者間ネッティング、証拠金、デフォルト・ウォーターフォール）を Zero-TEE・耐量子暗号で構成可能にし、商業フェーズ1として既存カストディ Vault 間の非カストディ・Zero-TVL ステーブルコイン相殺（USDC/EURC）を提供します。', 'zkfmi.com を見る', ZK + 'ja/', ''),
   ('02 · 債権化アプリケーション', 'Aethel', 'プログラム可能な支払ストリーム債権基盤。組成・与信審査・秘匿保証・資金供給・回収管理を独立した規制事業者の限定権限へ分離し、Aethel 自身は資金を保有せず EVM ステーブルコイン・zkFMI・銀行 attested レールの 3 系統で決済します。', 'aethel.fi を見る', AETHEL + 'ja/', 'aleph'),
  ],

  'pr_eb': '設計原理',
  'pr_h2': '状態機械を動かす、一文字。',
  'quote': '粘土に אמת（真理）と記せばゴーレムは動き出し、先頭の一文字を消せば מת（停止）が残る。',
  'name_p': f'{WORDMARK}はこの不変条件を金融市場インフラへ実装しています。暗号証明がその一文字です。証明が検証される限り債務は清算・決済され、証明を欠けば運営者の合意があっても台帳の状態は動きません。Aemeth はジョン・ディーの Sigillum Dei Aemeth に由来する歴史的綴りであり、æ はその合字です。',
  'laws': [
   ('構造的な非カストディ原則', '顧客署名鍵の不保持、オムニバス口座の不保持、スマートコントラクト上の Zero-TVL。'),
   ('ハードウェア非依存の秘匿計算', '単一ベンダーの TEE（SGX 等）に依存せず、分散 MPC とゼロ知識証明で機密性を担保。'),
   ('耐量子暗号の標準実装', 'すべての承認・通信・証明境界に NIST FIPS 準拠のハイブリッド耐量子暗号とハッシュベース証明を配備。'),
  ],
  'src': [('ゴーレム伝説（ベルリン・ユダヤ博物館）', 'https://www.jmberlin.de/en/golem-from-mysticism-to-minecraft'), ('Sigillum Dei Aemeth, Sloane MS 3188', 'https://www.esotericarchives.com/dee/sl3188.htm')],
  'erase': '文字を消す', 'restore': '書き戻す',
  'state_on': '証明あり · 状態は遷移可能', 'state_off': '証明なし · 状態は凍結',

  'eng_eb': '機関向け共同実証',
  'eng_h2': '実資金リスクゼロの 2 つの実証トラック。',
  'eng_p': 'カストディアン、事業会社・商社財務、EEA 決済事業者（PSP）、市場インフラ運用チームとの 60 日間共同実証を受け付けています。',
  'tracks': [
   ('Track A · 多者間決済', '60 日間・実資金リスクゼロ相殺パイロット', '最初の 30 日で匿名化済み過去データによる流動性圧縮診断を実施し、後半 30 日で Taurus・Sygnum・Fireblocks・Safe のテストネット Vault 連携を検証します。', 'zkfmi.com の 60 日パイロット詳細', ZK + 'ja/pilot.html'),
   ('Track B · 債権化・与信', 'マルチプロバイダ債権化 PoC', '組成・与信・秘匿保証・資金供給の権限分離と、選択した決済レールとの接続を自社の役割別鍵で評価します。', 'aethel.fi の PoC 詳細', AETHEL + 'ja/#pilot'),
  ],
  'gate_h3': 'ガバナンス・非カストディ原則・本番監査ゲート',
  'gate_p': '本ソフトウェア群は独自トークンを持たず、顧客資金および署名鍵を一切預からない非カストディ型のオープンソース（Rust / Solidity）として公開されています。実資金を用いた本番稼働にあたっては、独立第三者機関によるスマートコントラクト監査および暗号監査、HSM 鍵管理連携、ならびに各法域における決済ファイナリティの法的確認を必須ゲートとしています。60 日間の共同実証（パイロット）はすべて匿名化済みの過去取引データおよびテストネット上の非カストディ Vault のみで実施され、実資金リスクは一切発生しません。',
  'eng_a': '60 日パイロット案内', 'eng_b': 'GitHub Organization',

  'f_tag': f'{WORDMARK}（Aemeth）· 金融市場インフラ開発スタジオ',
  'f_note': f'{WORDMARK}は金融市場インフラ基盤 zkFMI と支払ストリーム債権基盤 Aethel を開発しています。非カストディ・独自トークンなし。',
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
        f'<div class="col {cls}"><span class="kicker">{escape(k)}</span><h3>{escape(t)}</h3><p>{escape(b)}</p>'
        f'<a class="more" href="{href}">{escape(more)} <span class="arr">↗</span></a></div>'
        for k, t, b, more, href, cls in d['pillars'])
    laws = ''.join(f'<li><b>{escape(t)}</b><span>{escape(b)}</span></li>' for t, b in d['laws'])
    tracks = ''.join(
        f'<div class="track"><span class="kicker">{escape(k)}</span><h3>{escape(t)}</h3><p>{escape(b)}</p>'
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
<h1>{escape(d['h1'])}</h1>
<p class="lede">{escape(d['lede'])}</p>
<div class="actions"><a class="btn primary" href="{d['cta_href']}">{escape(d['cta'])} <span class="arr">↗</span></a><a class="btn" href="{d['cta2_href']}">{escape(d['cta2'])} <span class="arr">↓</span></a></div>
<p class="hero-note">{hero_note}</p>
</div>
<figure class="glyph" aria-hidden="true"><svg viewBox="-10 -10 120 120"><circle class="ring" cx="50" cy="50" r="58"/><path d="{GLYPH_HERO}"/></svg><figcaption>{escape(d['glyph_cap'])}</figcaption></figure>
</div></section>

<section class="section" id="pillars"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['pil_eb'])}</p><div><h2>{escape(d['pil_h2'])}</h2><p>{escape(d['pil_p'])}</p></div></div>
<div class="cols">{pillars}</div>
</div></section>

<section class="section night" id="principle"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['pr_eb'])}</p><div><h2>{escape(d['pr_h2'])}</h2></div></div>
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
<div class="head"><p class="eyebrow">{escape(d['eng_eb'])}</p><div><h2>{escape(d['eng_h2'])}</h2><p>{escape(d['eng_p'])}</p></div></div>
<div class="tracks">{tracks}</div>
<div class="gate">
<h3>{escape(d['gate_h3'])}</h3>
<div>
<p>{escape(d['gate_p'])}</p>
<div class="actions"><a class="btn primary" href="{zk}pilot.html">{escape(d['eng_a'])} <span class="arr">↗</span></a><a class="btn" href="{GITHUB}">{escape(d['eng_b'])} <span class="arr">↗</span></a></div>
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

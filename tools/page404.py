# Vytvoří site/404.html z hlavičky a patičky úvodní stránky.
import re, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
s = open(os.path.join(B, 'index.html'), encoding='utf-8').read()
head = s[:s.index('<!-- HERO + HEADER -->')]
head = re.sub(r'<title>.*?</title>', '<title>Stránka nenalezena | AR podlahy</title>', head)
head = head.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex, follow">')
head = re.sub(r'<link rel="canonical"[^>]*>\s*', '', head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
head = re.sub(r'<meta (?:property="og:[^"]*"|name="description")[^>]*>\s*', '', head)
hs = s.index('<!-- HERO + HEADER -->')
header = s[s.index('<header', hs):s.index('</header>', hs) + 9]
foot = s[s.index('<!-- FOOTER -->'):]
A = 'display: inline-block; padding: 15px 24px; border-radius: 8px; font-weight: 800; text-decoration: none;'
links = [('/drevene-podlahy-praha/', 'Dřevěné podlahy'), ('/parkety-praha/', 'Parkety'), ('/vinylove-podlahy-praha/', 'Vinyl'), ('/pvc-podlahy-praha/', 'PVC'), ('/koberce-praha/', 'Koberce'), ('/o-nas/', 'O nás')]
body = f'''<!-- HERO + HEADER -->
<section class="hero" style="color: #fff;">
{header}
<div style="max-width: 1240px; margin: 0 auto; padding: clamp(56px, 10vw, 120px) 24px; display: flex; flex-direction: column; gap: 22px;">
<p style="margin: 0; font-size: 15px; font-weight: 800; letter-spacing: .12em; color: #c9a877;">CHYBA 404</p>
<h1 style="margin: 0; font-size: clamp(36px, 6vw, 64px); line-height: 1.05; font-weight: 900; max-width: 760px;">Tuhle stránku jsme nenašli</h1>
<p style="margin: 0; font-size: 19px; line-height: 1.6; max-width: 620px; color: rgba(255,255,255,.82);">Adresa se mohla změnit nebo stránka už neexistuje. Pokračujte na úvod, nebo nám rovnou zavolejte.</p>
<div style="display: flex; flex-wrap: wrap; gap: 12px;"><a href="/" style="{A} background: #8a6a3f; color: #fff;">Na úvodní stránku</a><a href="tel:+420605257236" style="{A} border: 1px solid rgba(255,255,255,.5); color: #fff;">+420 605 257 236</a><a href="/kontakty/" style="{A} border: 1px solid rgba(255,255,255,.5); color: #fff;">Kontakty</a></div>
<nav aria-label="Služby" style="display: flex; flex-wrap: wrap; gap: 8px 22px; font-size: 16px; padding-top: 8px;">{"".join(f'<a href="{u}" style="color: rgba(255,255,255,.85);">{t}</a>' for u, t in links)}</nav>
</div>
</section>

'''
open(os.path.join(B, '404.html'), 'w', encoding='utf-8').write(head + body + foot)
print('404.html ok')

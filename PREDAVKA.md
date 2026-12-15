# Předávka – redesign webu AR podlahy (stav 9. 11. 2026)

## Projekt
- Klient: AR podlahy (Lukáš / Aleš Sebastianides), www.ar-podlahy.cz. **Informace z ar-podlahy.cz platí vždy.**
- Design (Claude Design artifact): https://claude.ai/code/artifact/2999c7a1-a211-4579-a5bc-73105fa42362
- Živý náhled: https://redesign.ar-podlahy.cz (Zerops, skrytý před Googlem)
- Repo: GitHub `foureight/ar-podlahy`, branch main, statický web ve složce `site/`
- Zerops redeploy (bez auto-deploye): přes Chrome otevřít https://app.zerops.io/service-stack/ywkPXF09TBmBV8pRlsTh3A/deploy → „Trigger re-deploy“ → „Re-trigger pipeline“ → po ~70 s ověřit web.
- Google Doc pro klienta „co doplnit a opravit“: https://docs.google.com/document/d/1mmqknveG032SdpGa2ZgzdJ17enROZxIn4FfSz0ArPQ8/edit

## Co je hotové
- Homepage (desktop + mobil), Kontakty, O nás, menu „Co děláme“ (logo vede na homepage).
- 14 landing pages: dřevěné podlahy, parkety, vinyl, PVC, koberce, historické podlahy, laminát, korek, lité stěrky, terasy, příprava podkladu, interiérové dveře, vchodové dveře, rekonstrukce – každá desktop + mobil.
- Kalkulačka orientační ceny (ceny bez DPH, stěrka 250 Kč/m², lišty od 59 Kč/bm), poptávkový formulář (zatím jen otevře e-mail).
- Sjednocená fakta: „Záruka až 12 let na materiál, 24 měsíců na práci“; montáž do 7 pracovních dní (100 m² vč. podkladu); sada na údržbu zdarma nad 100 m²; tel. +420 605 257 236, info@ar-podlahy.cz.
- Google mapa (béžová, zelený špendlík), Google recenze (10 hodnocení, 5,0 – texty recenzí se nekopírují).
- Fotky budov z Wikimedie (Úřad vlády, Kramářova vila, Pražský hrad) – zůstávají i s řádkem kreditu v patičce.
- 22 vlastních fotek z ar-podlahy.cz/projekty → sekce „Z našich realizací“ na 8 landing pages (v mobilním návrhu drevo/parkety vynecháno kvůli limitu výšky plátna ~8192 px; živý web je má).

## Co zbývá / nabídnuto
- Doplnit od klienta: chybějící ceny (vinyl, PVC, koberce, laminát, korek, terasy, stěrky, dveře…), texty vchodových dveří a rekonstrukcí, vlastní fotky referencí.
- Kam posílat poptávky z formuláře (endpoint).
- GDPR, obchodní podmínky, cookies (odkazy v patičce zatím nikam).
- Blog – přenést nebo skrýt.
- Automatické načítání Google recenzí (potřeba Places API klíč).
- Napojení domény ar-podlahy.cz a přesměrování starých URL po schválení.

## Poznámka k nástrojům
Generátory stránek (pages.py, landing.py, landing_more.py, mobile.py, facts.py) jsou zkopírované v repu ve složce `tools/` (cesty v nich vedou do dočasného prostoru staré konverzace – při dalším použití je upravit). Design soubory (.dc.html, canvas.json) jdou stáhnout z design artifactu.

## Stav k 19. 11. 2026 večer
- **Ostrý web běží na https://www.ar-podlahy.cz** (Zerops služba `web`). DNS v Cloudflare (účet nicneninemozne@gmail.com): `ar-podlahy.cz` CNAME → `27ds0jrma38v7clq5krtq64ebk0.prg1-zerops.zone` (DNS only), `www` CNAME → `ar-podlahy.cz`. MX (mail.hukot.net) beze změny. Staré A záznamy byly 3.125.172.46 a 3.73.27.108 (pro případný návrat).
- Indexace povolena (robots.txt + sitemap.xml), 301 ze starých adres (`zerops.yml`, routing.redirects). Apex a redesign zatím servírují stejný obsah (canonical vede na www) – doménové přesměrování přes absolutní URL v zerops.yml způsobilo smyčku, proto je vypnuté.
- Nasazení: GitHub Actions `.github/workflows/deploy.yml` po každém pushi na main (secret `ZEROPS_TOKEN`, variable `ZEROPS_API_SERVICE_ID`).
- Formuláře → vlastní API `api/` (Zerops služba `api`, https://api-2f78-3000.prg1.zerops.app/poptavka), SMTP mail.hukot.net:587 STARTTLS, odesílá na poptavky@ar-podlahy.cz. Heslo `SMTP_PASS` nastavuje klient v Zerops (env secret služby api).
- Generátory jsou v `tools/` (aktuální: client_1119.py = ceny a texty od klienta, llms.py, seo.py).

## Stav k 27. 11. 2026 – vlastní nginx na službě web
- `zerops.yml` → `web` používá `run.siteConfigPath: site.conf` místo `run.routing` (routing dělal substring match domén → nešlo přesměrovat bez www).
- `site.conf` generuje `python3 tools/nginx_conf.py` ze `tools/redirects.json` (64 starých URL). Obsahuje: ar-podlahy.cz → https://www.ar-podlahy.cz (301), hlavičky, skutečné 404 se stránkou `site/404.html` (generuje `python3 tools/page404.py`, spouštět po každém buildu úvodní stránky).
- Poptávky: formulář → API → poptavky@ar-podlahy.cz; kontaktní e-mail na webu info@ar-podlahy.cz; pole jméno, příjmení, telefon, e-mail, místo, kraj (povinná); e-mail obsahuje výpočet z kalkulačky.

## GA4 + cookie lišta (12/2026)
- Google Analytics 4: účet „AR podlahy“, služba ar-podlahy.cz, měřicí ID `G-7GCE6M9ZCS` (správci: tforejt0048@gmail.com, nicneninemozne@gmail.com).
- `site/consent.js` = cookie lišta (Přijmout / Odmítnout); gtag.js se načte až po souhlasu. Odkazy „Cookies“ v patičce (`#nastaveni-cookies`) lištu znovu otevřou.
- Po každém přegenerování stránek spustit `python3 tools/consent_inject.py` (vloží `<script src="/consent.js">` do všech HTML; idempotentní).

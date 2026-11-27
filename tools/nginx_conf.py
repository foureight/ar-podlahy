# Generuje nginx konfiguraci pro Zerops Static (run.siteConfigPath): apex -> www, staré URL, skutečné 404.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(D, 'redirects.json')))
L = []
for f, t in R:
    if f.endswith('/*'):
        L.append(f'    location ^~ {f[:-1]} {{ return 301 {t}; }}')
    elif f.endswith('/'):
        L.append(f'    location ^~ {f} {{ return 301 {t}; }}')
    else:
        L.append(f'    location = {f} {{ return 301 {t}; }}')
conf = '''server {
    listen 80 default_server;
    listen [::]:80 default_server;
    server_name _;
    root /var/www/site;
    index index.html;
    charset utf-8;
    charset_types text/plain text/css text/xml application/json application/javascript application/xml;
    absolute_redirect off;
    gzip on;
    gzip_types text/plain text/css text/xml application/json application/javascript application/xml image/svg+xml;

    # ar-podlahy.cz (bez www) -> https://www.ar-podlahy.cz
    if ($host ~* ^ar-podlahy\\.cz$) { return 301 https://www.ar-podlahy.cz$request_uri; }

    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    add_header Strict-Transport-Security "max-age=31536000" always;
    add_header Cache-Control "no-cache" always;

    location ^~ /.git { return 404; }

    # staré adresy z původního webu
%s

    location / {
        try_files $uri $uri.html $uri/index.html =404;
    }

    error_page 404 /404.html;
    location = /404.html { internal; }
}
''' % '\n'.join(L)
open(os.path.join(D, '..', 'site.conf'), 'w').write(conf)
print('site.conf', len(L), 'redirects')

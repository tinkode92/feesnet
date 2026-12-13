"""Assemble index.html from index.src.html: wordmark, icons, French thin spaces, favicon."""
import re
src = open('index.src.html', encoding='utf-8').read()

# provisional mark: a hand-drawn four-point sparkle (the fairy's wand), until the Magnific logo is chosen
STAR = 'M50 2C53 33 67 47 98 50C67 53 53 67 50 98C47 67 33 53 2 50C33 47 47 33 50 2Z'
def star(cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} viewBox="0 0 100 100" aria-hidden="true" focusable="false"><path fill="currentColor" d="{STAR}"/></svg>'
SYMBOL = ('<svg class="cl-close__sym" viewBox="0 0 200 200" aria-hidden="true" focusable="false"><g fill="currentColor">'
          f'<path transform="translate(30 30) scale(1.3)" d="{STAR}"/>'
          f'<path transform="translate(140 16) scale(.4)" d="{STAR}"/>'
          f'<path transform="translate(150 132) scale(.24)" d="{STAR}"/></g></svg>')
def logo(cls):
    return f'<span class="{cls}">Fées&nbsp;Net{star()}</span>'

ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
PHONE = ICON.format(w=1.6, d='M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z')
WA = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.61-.92-2.21-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.23 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.12-.27-.2-.57-.35zM12.05 21.5h-.01a9.4 9.4 0 0 1-4.8-1.31l-.34-.2-3.56.93.95-3.47-.22-.36a9.4 9.4 0 0 1-1.44-5.02c0-5.2 4.23-9.43 9.43-9.43 2.52 0 4.89.98 6.67 2.76a9.37 9.37 0 0 1 2.76 6.67c0 5.2-4.23 9.43-9.44 9.43zm8.03-17.46A11.27 11.27 0 0 0 12.05.72C5.8.72.7 5.8.7 12.07c0 2 .52 3.95 1.52 5.67L.6 23.28l5.67-1.49a11.3 11.3 0 0 0 5.78 1.47h.01c6.26 0 11.35-5.09 11.35-11.35 0-3.03-1.18-5.88-3.33-8.02z"/></svg>')
def hours(t):
    return re.sub(r'(\d) (h|min)\b', '\\1\u00a0\\2', t)  # "9 h" never splits across lines
def typo(body):
    return re.sub(r'>([^<]+)<', lambda m: '>' + hours(m.group(1)) and '>' +re.sub(r' ([:;?!])', ' \\1', m.group(1)).replace(' :', ' :') + '<', body)

src = re.sub(r'<!--LOGO:([\w-]+)-->', lambda m: logo(m.group(1)), src)
src = src.replace('<!--SYMBOL-->', SYMBOL).replace('<!--PHONE-->', PHONE).replace('<!--WA-->', WA)
src = src.replace('<!--ARROW-->', ICON.format(w=2, d='M7 7h10v10M7 17 17 7'))
src = src.replace('<!--CHECK-->', ICON.format(w=2.2, d='M20 6 9 17l-5-5'))
src = src.replace('<!--PLUS-->', ICON.format(w=2, d='M12 5v14M5 12h14'))
head, rest = src.split('<body', 1)
body, tail = rest.split('<script>', 1)
src = head + '<body' + typo(hours(body)) + '<script>' + tail
assert '<!--' not in src.replace('<!-- ', ''), re.findall(r'<!--\S+', src)
open('index.html', 'w', encoding='utf-8').write(src)
# favicon: the sparkle alone, gold, no background
open('assets/logo/favicon.svg', 'w', encoding='utf-8').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path fill="#A9822F" d="{STAR}"/></svg>')
print('ok', len(src))

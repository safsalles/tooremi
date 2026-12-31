"""Gera en/index.html a partir do index.html, usando os textos em data-en.
Rodar na raiz do site depois de editar a página inicial: python ferramentas/gera_en.py"""
import pathlib, re

pagina = pathlib.Path('index.html').read_text(encoding='utf-8')

def troca(antigo, novo):
    global pagina
    assert antigo in pagina, f'não achei: {antigo}'
    pagina = pagina.replace(antigo, novo)

pagina, n = re.subn(r'<(\w+)([^>]*?) data-en="([^"]*)"([^>]*)>[^<]*</\1>', r'<\1\2\4>\3</\1>', pagina)
assert n and 'data-en' not in pagina, 'sobrou texto sem traduzir'
pagina = re.sub(r'(src|href|poster)="(?!https?:|#|\.\./)([^"]*)"', r'\1="../\2"', pagina)
troca('<html lang="pt-BR">', '<html lang="en">')
troca('Tooremi: joguinhos feitos a 16 patas', 'Tooremi: little games made by 16 paws')
troca('A Tooremi é um estúdio pequenininho de joguinhos de todo tipo.', 'Tooremi is a tiny studio making little games of every kind.')
troca('Tooremi, feito a 16 patas', 'Tooremi, made by 16 paws')
troca('Um estúdio pequenininho de joguinhos de todo tipo.', 'A tiny studio making little games of every kind.')
troca('<meta property="og:url" content="https://tooremi.com.br/">', '<meta property="og:url" content="https://tooremi.com.br/en/">')
troca('<link rel="canonical" href="https://tooremi.com.br/">', '<link rel="canonical" href="https://tooremi.com.br/en/">')
troca('aria-label="Idioma"', 'aria-label="Language"')
troca('href="../en/" lang="en"', 'href="./" lang="en" aria-current="page"')
troca('href=".././" lang="pt-BR" aria-current="page"', 'href="../" lang="pt-BR"')
troca('href="../blog/', 'href="blog/')  # o blog tem versão própria em en/blog/
pathlib.Path('en').mkdir(exist_ok=True)
pathlib.Path('en/index.html').write_text(pagina, encoding='utf-8', newline='\n')
print('en/index.html pronto,', n, 'textos')

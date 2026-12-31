"""Gera o dev blog a partir de blog/dias.json.
Rodar na raiz do site depois de escrever um dia novo: python ferramentas/gera_blog.py
Cria blog/index.html, en/blog/index.html, atualiza os três últimos dias na página inicial e refaz en/index.html."""
import datetime, html, json, pathlib, re, runpy

dias = json.loads(pathlib.Path('blog/dias.json').read_text(encoding='utf-8'))
dias.sort(key=lambda d: d['dia'], reverse=True)
assert len({d['dia'] for d in dias}) == len(dias), 'dia repetido'
MES = [['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'],
       ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']]
NOME = {'coragem':('Coragem','Courage'),'amizade':('Amizade','Friendship'),'amor':('Amor','Love'),'conhecimento':('Conhecimento','Knowledge'),
        'sinceridade':('Sinceridade','Sincerity'),'confianca':('Confiança','Reliability'),'esperanca':('Esperança','Hope'),'luz':('Luz','Light')}

def data(d, l):
    x = datetime.date.fromisoformat(d['dia'])
    return f'<b>{x.day}</b>{MES[l][x.month-1]}'

def midia(m, l, raiz):
    # raiz leva até a pasta do site; os arquivos do json são relativos a blog/
    c = lambda s: raiz + (s[3:] if s.startswith('../') else 'blog/' + s)
    a = lambda: html.escape(m['alt'][l])
    if m['tipo'] == 'imagem':
        return f'<img class="foto" src="{c(m["src"])}" width="{m["w"]}" height="{m["h"]}" loading="lazy" alt="{a()}">'
    if m['tipo'] == 'video':
        return f'<video class="foto" muted loop playsinline preload="none" poster="{c(m["poster"])}" src="{c(m["src"])}" aria-label="{a()}"></video>'
    if m['tipo'] == 'antes':
        t = [('Original','Em HD'),('Original','In HD')][l]
        return '<div class="antes">' + ''.join(f'<figure><img src="{c(m[k])}" width="{m["w"]}" height="{m["h"]}" loading="lazy" alt=""><figcaption>{n}</figcaption></figure>' for k, n in zip(('antes','depois'), t)) + '</div>'
    if m['tipo'] == 'versoes':
        return '<div class="versoes">' + ''.join(f'<figure><img src="{c(i[0])}" width="301" height="305" loading="lazy" alt=""><figcaption>{i[1+l]}</figcaption></figure>' for i in m['itens']) + '</div>'
    if m['tipo'] == 'brasoes':
        return f'<div class="brasoes" role="group" aria-label="{a()}">' + ''.join(f'<img src="{raiz}digimon/midia/{i}.webp" loading="lazy" alt="{NOME[i][l]}">' for i in m['itens']) + '</div>'
    raise ValueError(m['tipo'])

def entrada(d, l, raiz):
    s = f'<article id="{d["dia"]}">\n<a class="dia" href="#{d["dia"]}"><time datetime="{d["dia"]}">{data(d, l)}</time></a>\n<div>\n<h2>{d["titulo"][l]}</h2>\n<p>{d["texto"][l]}</p>\n'
    if 'midia' in d: s += midia(d['midia'], l, raiz) + '\n'
    s += '<ul>' + ''.join(f'<li>{i[l]}</li>' for i in d['lista']) + '</ul>\n'
    if 'nota' in d: s += f'<p class="nota">{d["nota"][l]}</p>\n'
    if 'link' in d: s += f'<div class="acts"><a class="btn go" href="{d["link"][0]}">{d["link"][1+l]}</a></div>\n'
    return s + '</div>\n</article>'

T = [dict(lang='pt-BR', url='blog/', titulo='Dev blog da Tooremi', desc='O que a Tooremi fez em cada dia.', proj='Projetos', redes='Redes', idioma='Idioma',
          intro='O que a gente fez em cada dia, do mais novo para o mais antigo. O mod do Digimon ainda está em teste e não foi lançado.',
          mao='Tooremi, feito a 16 patas', volta='Voltar ao início',
          aviso='O mod do Digimon é um projeto de fã, sem ligação com a Bandai, a Bandai Namco ou a Toei Animation e sem o aval delas. Digimon e Digimon World pertencem aos seus donos.',
          base='Feito sobre o <a href="https://github.com/Feerdus95/dw3-native-port">dw3-native-port</a>, de Feerdus95, e o <a href="https://github.com/ReGame-Labs/dw3_decomp">dw3_decomp</a>, da ReGame-Labs.'),
     dict(lang='en', url='en/blog/', titulo='Tooremi dev blog', desc='What Tooremi did each day.', proj='Projects', redes='Follow', idioma='Language',
          intro='What we did each day, newest first. The Digimon mod is still in testing and has not been released.',
          mao='Tooremi, made by 16 paws', volta='Back to the home page',
          aviso='The Digimon mod is a fan project with no ties to Bandai, Bandai Namco or Toei Animation, and not endorsed by them. Digimon and Digimon World belong to their owners.',
          base='Built on <a href="https://github.com/Feerdus95/dw3-native-port">dw3-native-port</a>, by Feerdus95, and <a href="https://github.com/ReGame-Labs/dw3_decomp">dw3_decomp</a>, by ReGame-Labs.')]
modelo = pathlib.Path('ferramentas/blog-modelo.html').read_text(encoding='utf-8')
for l, t in enumerate(T):
    raiz = ['../', '../../'][l]
    v = dict(t, raiz=raiz, entradas='\n'.join(entrada(d, l, raiz) for d in dias),
             pt=['<a href="./" lang="pt-BR" aria-current="page">PT</a>', '<a href="../../blog/" lang="pt-BR">PT</a>'][l],
             en=['<a href="../en/blog/" lang="en">EN</a>', '<a href="./" lang="en" aria-current="page">EN</a>'][l])
    pag = re.sub(r'\{\{(\w+)\}\}', lambda m: v[m[1]], modelo)
    p = pathlib.Path(t['url']); p.mkdir(parents=True, exist_ok=True)
    (p / 'index.html').write_text(pag, encoding='utf-8', newline='\n')

ini = pathlib.Path('index.html'); s = ini.read_text(encoding='utf-8')
def bloco(d):
    x = datetime.date.fromisoformat(d['dia']); m = x.month - 1
    return (f'<li><a href="blog/#{d["dia"]}"><time class="dia" datetime="{d["dia"]}"><b>{x.day}</b><span data-en="{MES[1][m]}">{MES[0][m]}</span></time>'
            f'<strong data-en="{html.escape(d["titulo"][1])}">{d["titulo"][0]}</strong></a></li>')
novo, n = re.subn(r'(<!-- dias -->).*?(<!-- /dias -->)', lambda m: m[1] + '\n' + '\n'.join(map(bloco, dias[:3])) + '\n' + m[2], s, flags=re.S)
assert n == 1, 'marcas <!-- dias --> não encontradas no index.html'
ini.write_text(novo, encoding='utf-8', newline='\n')
print(len(dias), 'dias no blog')
runpy.run_path('ferramentas/gera_en.py')

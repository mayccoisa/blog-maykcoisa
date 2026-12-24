"""Leva os cases e projetos do portfólio para o Ghost, em português e inglês.

Uso:
    python scripts/importar-cases.py --banco ghost/previa/data/ghost.db
    python scripts/importar-cases.py --banco ... --remover

Os textos vivem em conteudo/cases/pt.json e en.json, as imagens em conteudo/cases/img/ e
os diagramas em conteudo/cases/diagramas/. Cada case vira um post com o assunto
WeON, Produtos ou Jogos, que é o que o filtro da página inicial usa.

O inglês fica em /en/ (rotas em ghost/routes.yaml). Cada texto em inglês tem o
assunto interno #en, endereço próprio (campo "endereco", porque o Ghost não aceita
dois posts com o mesmo slug) e divide com o original o assunto #par-<slug>, que é o
que liga uma versão à outra no seletor de idioma. Os artigos em inglês vêm de
conteudo/artigos/<slug>/artigo.en.py.

Os rótulos curtos de cada linha ("141 clientes") são assuntos internos do Ghost
(#rotulo-...): não viram página, e o texto mostrado é a descrição do assunto.

Case com artigo próprio no blog (hoje só o Palworld) não vira um post novo: o
artigo recebe o assunto, os rótulos e, no fim, as partes do case que ele não traz.

O Ghost que usa o banco precisa estar parado. Rodar de novo atualiza tudo.
"""

import argparse
import html
import importlib.util
import json
import math
import os
import re
import secrets
import shutil
import sqlite3
import sys
import unicodedata
import uuid

from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASES = os.path.join(RAIZ, "conteudo", "cases")
MARCA_INICIO, MARCA_FIM = "<!-- case:inicio -->", "<!-- case:fim -->"
ASSUNTOS = {
    "pt": {
        "weon": ("weon", "WeON", "Cases do meu trabalho como Product Manager no WeON."),
        "produtos": ("produtos", "Produtos", "Produtos que construo por conta própria."),
        "jogos": ("jogos", "Jogos", "Estudos e jogos autorais."),
    },
    "en": {
        "weon": ("en-weon", "WeON", "Cases from my work as a Product Manager at WeON."),
        "produtos": ("en-products", "Products", "Products I build on my own."),
        "jogos": ("en-games", "Games", "Studies and original games."),
        "tecnologia": ("en-technology", "Technology",
                       "Tools, products, code and what is worth testing before it becomes routine."),
    },
}
COM_ARTIGO = {"palworld-card-game"}
DESTAQUE = "uaw"
TITULOS = {
    "pt": {
        "contexto_weon": "Contexto", "contexto": "O problema", "escolhas": "A escolha",
        "entregas": "O que entreguei", "mudou": "O que mudou", "solucao": "A solução",
        "processo": "A entrega", "resultados": "Resultados", "galeria": "Imagens",
        "aprendi": "O que aprendi construindo", "alt": "Ilustração do case {}",
    },
    "en": {
        "contexto_weon": "Context", "contexto": "The problem", "escolhas": "The choice",
        "entregas": "What I delivered", "mudou": "What changed", "solucao": "The solution",
        "processo": "The delivery", "resultados": "Results", "galeria": "Images",
        "aprendi": "What I learned building it", "alt": "Illustration for the case {}",
    },
}

_spec = importlib.util.spec_from_file_location(
    "artigos", os.path.join(RAIZ, "scripts", "criar-artigos-projetos.py"))
artigos = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(artigos)


def apelido(texto):
    sem_acento = unicodedata.normalize("NFD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sem_acento.lower()).strip("-")


def imagem(nome, **extra):
    with Image.open(os.path.join(CASES, "img", nome)) as im:
        return {"arquivo": nome, "tamanho": im.size, **extra}


def numeros_html(numeros):
    itens = "".join(
        f"<div><dt>{html.escape(n['label'])}</dt><dd>{html.escape(n['value'])}</dd></div>"
        for n in numeros)
    return f'<dl class="case-numeros">{itens}</dl>'


def galeria(case):
    return [("img", imagem(g["arquivo"], alt=g["legenda"] or case["titulo"],
                           legenda=g["legenda"], largura="wide")) for g in case["galeria"]]


def blocos_do_case(case, idioma):
    titulos = TITULOS[idioma]
    weon = case["tipo"] == "weon"
    b = []
    if case.get("numeros"):
        b.append(("html", numeros_html(case["numeros"])))
    if case.get("link"):
        b.append(("p", f"[{case['link']['label']}]({case['link']['url']})"))
    b += [("h2", titulos["contexto_weon" if weon else "contexto"]), ("p", case["contexto"])]
    if case.get("diagrama"):
        with open(os.path.join(CASES, "diagramas", f"{case['diagrama']}.{idioma}.html"), encoding="utf8") as f:
            b.append(("html", f.read().strip()))
    for chave, tipo in (("escolhas", "ul"), ("entregas", "ul"), ("mudou", "p"),
                        ("solucao", "p"), ("processo", "ul"), ("resultados", "p")):
        if case.get(chave):
            b += [("h2", titulos[chave]), (tipo, case[chave])]
    if case["galeria"]:
        b += [("h2", titulos["galeria"]), *galeria(case)]
    return b


def bloco_lexical(tipo, valor, url):
    if tipo == "html":
        return {"type": "html", "version": 1, "html": valor}
    return artigos.bloco_lexical(tipo, valor, url)


def bloco_html(tipo, valor, url):
    if tipo == "html":
        return f"<!--kg-card-begin: html-->\n{valor}\n<!--kg-card-end: html-->"
    return artigos.bloco_html(tipo, valor, url)


def url_imagem(arquivo):
    return f"__GHOST_URL__/content/images/cases/{arquivo}"


def garantir_assunto(conn, slug, nome, descricao, interno=False):
    linha = conn.execute("select id from tags where slug = ?", (slug,)).fetchone()
    if linha:
        conn.execute("update tags set name = ?, description = ? where id = ?", (nome, descricao, linha[0]))
        return linha[0]
    novo = secrets.token_hex(12)
    conn.execute(
        "insert into tags (id, name, slug, description, visibility, created_at, updated_at) values (?,?,?,?,?,?,?)",
        (novo, nome, slug, descricao, "internal" if interno else "public", artigos.atual(), artigos.atual()))
    return novo


def marcar_par(conn, post_id, slug, idioma):
    """Liga as duas versões do mesmo texto e marca a que está em inglês."""
    ids = [garantir_assunto(conn, f"hash-par-{slug}", f"#par-{slug}", None, True),
           garantir_assunto(conn, "hash-traduzido", "#traduzido", None, True)]
    if idioma == "en":
        ids.append(garantir_assunto(conn, "hash-en", "#en", None, True))
    for ordem, tag in enumerate(ids):
        conn.execute("delete from posts_tags where post_id = ? and tag_id = ?", (post_id, tag))
        conn.execute("insert into posts_tags (id, post_id, tag_id, sort_order) values (?,?,?,?)",
                     (secrets.token_hex(12), post_id, tag, 90 + ordem))


def ligar_assuntos(conn, post_id, case, idioma):
    """Põe o assunto do case na frente e os rótulos no fim, sem perder os demais."""
    principal = garantir_assunto(conn, *ASSUNTOS[idioma][case["tipo"]])
    prefixo = "en-" if idioma == "en" else ""
    textos = [("area", case["area"])]
    if case.get("estado"):
        textos.append(("estado", case["estado"]))
    textos += [("rotulo", rotulo) for rotulo in case["chips"]]
    ids = []
    for papel, texto in textos:
        slug = f"{papel}-{prefixo}{apelido(texto)}"
        ids.append(garantir_assunto(conn, f"hash-{slug}", f"#{slug}", texto, True))
    mantidos = [r[0] for r in conn.execute(
        "select t.id from posts_tags pt join tags t on t.id = pt.tag_id "
        "where pt.post_id = ? and t.visibility = 'public' and t.id <> ? order by pt.sort_order",
        (post_id, principal))]
    conn.execute("delete from posts_tags where post_id = ?", (post_id,))
    for ordem, tag in enumerate([principal, *mantidos, *ids]):
        conn.execute("insert into posts_tags (id, post_id, tag_id, sort_order) values (?,?,?,?)",
                     (secrets.token_hex(12), post_id, tag, ordem))
    marcar_par(conn, post_id, case["slug"], idioma)


def gravar_case(conn, autor, case, ordem, idioma):
    slug = case.get("endereco", case["slug"])
    artigos.apagar(conn, slug)
    blocos = blocos_do_case(case, idioma)
    lexical = json.dumps({"root": {"children": [bloco_lexical(t, v, url_imagem) for t, v in blocos],
                                   "direction": "ltr", "format": "", "indent": 0,
                                   "type": "root", "version": 1}}, ensure_ascii=False)
    corpo = "\n".join(bloco_html(t, v, url_imagem) for t, v in blocos)
    texto = artigos.texto_puro(blocos)
    leitura = max(1, math.ceil(len(texto.split()) / 230))
    # Vários cases têm a mesma data: o minuto mantém a ordem do portfólio
    publicado = f"{case['data']} 12:{59 - ordem:02d}:00"
    post_id = secrets.token_hex(12)
    conn.execute(
        """
        insert into posts (
            id, uuid, title, slug, mobiledoc, lexical, html, comment_id, plaintext,
            feature_image, featured, type, status, locale, visibility,
            email_recipient_filter, created_at, updated_at, published_at, published_by,
            custom_excerpt, auto_excerpt, reading_time, show_title_and_feature_image
        ) values (?,?,?,?,NULL,?,?,?,?,?,?,'post','published',NULL,'public','all',?,?,?,?,?,?,?,1)
        """,
        (post_id, str(uuid.uuid4()), case["titulo"], slug, lexical, corpo, post_id, texto,
         url_imagem(case["capa"]), int(case["slug"] == DESTAQUE), artigos.atual(), artigos.atual(), publicado,
         autor, case["resumo"], texto[:300], leitura))
    conn.execute(
        "insert into posts_meta (id, post_id, feature_image_alt) values (?,?,?)",
        (secrets.token_hex(12), post_id, TITULOS[idioma]["alt"].format(case["titulo"])))
    conn.execute("insert into posts_authors (id, post_id, author_id, sort_order) values (?,?,?,0)",
                 (secrets.token_hex(12), post_id, autor))
    ligar_assuntos(conn, post_id, case, idioma)
    print(f"case {idioma}: {slug} ({case['tipo']}, {leitura} min)")


def completar_artigo(conn, case, idioma):
    slug = case.get("endereco", case["slug"])
    linha = conn.execute("select id, lexical, html from posts where slug = ?", (slug,)).fetchone()
    if not linha:
        sys.exit(f"Artigo {slug} não existe neste banco.")
    post_id, lexical, corpo = linha
    blocos = [("html", MARCA_INICIO), ("h2", TITULOS[idioma]["aprendi"]), ("ul", case["processo"]),
              ("p", case["resultados"]), *galeria(case), ("html", MARCA_FIM)]
    arvore = json.loads(lexical)
    nos = arvore["root"]["children"]
    inicio = next((i for i, n in enumerate(nos) if n.get("html") == MARCA_INICIO), len(nos))
    arvore["root"]["children"] = nos[:inicio] + [bloco_lexical(t, v, url_imagem) for t, v in blocos]
    corpo = corpo.split("<!--kg-card-begin: html-->\n" + MARCA_INICIO)[0].rstrip()
    corpo += "\n" + "\n".join(bloco_html(t, v, url_imagem) for t, v in blocos)
    conn.execute("update posts set lexical = ?, html = ? where id = ?",
                 (json.dumps(arvore, ensure_ascii=False), corpo, post_id))
    ligar_assuntos(conn, post_id, case, idioma)
    print(f"artigo completado com o case: {slug}")


def gravar_artigos_em_ingles(conn, autor):
    garantir_assunto(conn, *ASSUNTOS["en"]["tecnologia"])
    for artigo in artigos.carregar_artigos("artigo.en.py"):
        artigos.apagar(conn, artigo["endereco"])
        artigos.gravar(conn, autor, artigo)
        for idioma, slug in (("pt", artigo["slug"]), ("en", artigo["endereco"])):
            linha = conn.execute("select id from posts where slug = ?", (slug,)).fetchone()
            if linha:
                marcar_par(conn, linha[0], artigo["slug"], idioma)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--banco", required=True, help="caminho do ghost.db que recebe os cases")
    parser.add_argument("--remover", action="store_true", help="apaga os posts criados por este script")
    args = parser.parse_args()
    banco = os.path.abspath(args.banco)
    if not os.path.exists(banco):
        sys.exit(f"Banco não encontrado em {banco}")
    cases = {}
    for idioma in ("pt", "en"):
        with open(os.path.join(CASES, f"{idioma}.json"), encoding="utf8") as f:
            cases[idioma] = json.load(f)
    shutil.copy2(banco, banco.replace(".db", "-antes-dos-cases.db"))
    conn = sqlite3.connect(banco)
    if args.remover:
        enderecos = [c.get("endereco", c["slug"]) for lista in cases.values() for c in lista
                     if c["slug"] not in COM_ARTIGO]
        enderecos += [a["endereco"] for a in artigos.carregar_artigos("artigo.en.py")]
        for slug in enderecos:
            if artigos.apagar(conn, slug):
                print(f"removido: {slug}")
    else:
        imagens = os.path.join(os.path.dirname(os.path.dirname(banco)), "images")
        shutil.copytree(os.path.join(CASES, "img"), os.path.join(imagens, "cases"), dirs_exist_ok=True)
        artigos.IMAGENS_GHOST = os.path.join(imagens, "projetos")
        autor = artigos.id_autor(conn)
        gravar_artigos_em_ingles(conn, autor)
        for idioma, lista in cases.items():
            for ordem, case in enumerate(lista):
                if case["slug"] in COM_ARTIGO:
                    completar_artigo(conn, case, idioma)
                else:
                    gravar_case(conn, autor, case, ordem, idioma)
        for slug, _, _ in ASSUNTOS["en"].values():
            conn.execute("update tags set canonical_url = ? where slug = ?",
                         (f"__GHOST_URL__/en/{slug.removeprefix('en-')}/", slug))
    conn.commit()
    conn.close()


if __name__ == "__main__":
    main()

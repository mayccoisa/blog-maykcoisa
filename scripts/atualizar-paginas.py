"""Cria ou atualiza no Ghost as páginas Portfólio e Sobre e todas as páginas em inglês.

Uso:
    python scripts/atualizar-paginas.py --banco ghost/previa/data/ghost.db

A página Portfólio é desenhada pelo tema (page-portfolio.hbs), então aqui ela só
precisa existir, com título e resumo para busca e compartilhamento. O texto da
Sobre vive neste arquivo.

As páginas em inglês têm slug "en-..." e o endereço definitivo em ghost/routes.yaml.

O Ghost que usa o banco precisa estar parado. Rodar de novo atualiza tudo.
"""

import argparse
import importlib.util
import json
import os
import secrets
import shutil
import sqlite3
import sys
import uuid

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location(
    "artigos", os.path.join(RAIZ, "scripts", "criar-artigos-projetos.py"))
artigos = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(artigos)

SOBRE = [
    ("p", "Oi, eu sou o Maycon. Trabalho com produto, gosto de tecnologia e passo boa parte do tempo livre entre jogos e projetos que começam como curiosidade."),
    ("p", "O Maykcoisa é onde essas coisas se encontram: o que escrevo, os cases do meu trabalho no WeON e os produtos e jogos que construo por conta própria. É um caderno aberto sobre o que vale a pena testar, entender e dividir."),
    ("h2", "O que você encontra aqui"),
    ("ul", [
        "[Artigos](__GHOST_URL__/#artigos): ferramentas, fluxos de trabalho e histórias de como as coisas foram feitas.",
        "[Cases](__GHOST_URL__/#weon): decisões de produto no WeON, com o contexto, a escolha e o que mudou.",
        "[Projetos](__GHOST_URL__/projetos/): produtos e jogos, dos que já uso todo dia aos que ainda são ideia.",
        "[Referências](__GHOST_URL__/referencias/): repositórios que já usei e recomendo.",
    ]),
    ("p", "Se você veio por causa de trabalho, comece pelo [portfólio](__GHOST_URL__/portfolio/): experiência, cases e currículo num lugar só."),
    ("h2", "Como eu penso"),
    ("p", "Gosto de ideias que saem do papel. Prefiro uma versão feia que funciona a um plano bonito que nunca começou, e continuo achando que a melhor forma de aprender é tentar."),
    ("quote", "Feito de curiosidade."),
    ("h2", "Sobre este site"),
    ("p", "O Maykcoisa é feito para leitura confortável: uma coluna estreita, tipografia grande e pouco ruído em volta. Sem pop-up e sem pressa."),
    ("p", "Se quiser acompanhar, o [RSS](__GHOST_URL__/rss/) é o caminho mais direto."),
]

ABOUT = [
    ("p", "Hi, I'm Maycon. I work with product, I like technology and I spend a good part of my free time on games and on projects that start out as curiosity."),
    ("p", "Maykcoisa is where these things meet: what I write, the cases from my work at WeON, and the products and games I build on my own. It is an open notebook about what is worth testing, understanding and sharing."),
    ("h2", "What you will find here"),
    ("ul", [
        "[Articles](__GHOST_URL__/en/#artigos): tools, workflows and stories of how things were made.",
        "[Cases](__GHOST_URL__/en/#weon): product decisions at WeON, with the context, the choice and what changed.",
        "[Projects](__GHOST_URL__/en/projects/): products and games, from the ones I use every day to the ones that are still an idea.",
        "[References](__GHOST_URL__/en/references/): repositories I have used and recommend.",
    ]),
    ("p", "If you are here because of work, start with my [portfolio](__GHOST_URL__/en/portfolio/): experience, cases and résumé in one place."),
    ("h2", "How I think"),
    ("p", "I like ideas that make it off the page. I prefer an ugly version that works to a beautiful plan that never started, and I still believe the best way to learn is to try."),
    ("quote", "Made of curiosity."),
    ("h2", "About this site"),
    ("p", "Maykcoisa is made for comfortable reading: a narrow column, large type and little noise around it. No pop-ups and no rush."),
    ("p", "If you want to follow along, [RSS](__GHOST_URL__/en/rss/) is the most direct way."),
]

PAGINAS = {
    "portfolio": {
        "titulo": "Portfólio",
        "blocos": [],
        "meta_titulo": "Maycon Rocha · Product Manager",
        "resumo": "Product Manager no WeON, em Curitiba. Cases de produto, experiência, competências e currículo.",
    },
    "sobre": {
        "titulo": "Sobre o Maycon",
        "blocos": SOBRE,
        "meta_titulo": None,
        "resumo": "Quem é o Maycon e o que você encontra no Maykcoisa: artigos, cases de produto e projetos próprios.",
    },
    "en-portfolio": {
        "titulo": "Portfolio",
        "blocos": [],
        "meta_titulo": "Maycon Rocha · Product Manager",
        "resumo": "Product Manager at WeON, based in Curitiba, Brazil. Product cases, experience, skills and résumé.",
        "endereco": "/en/portfolio/",
    },
    "en-projects": {
        "titulo": "Projects",
        "blocos": [],
        "meta_titulo": None,
        "resumo": "Games, extensions and tools that Maycon Rocha builds between one article and the next.",
        "endereco": "/en/projects/",
    },
    "en-references": {
        "titulo": "References",
        "blocos": [],
        "meta_titulo": None,
        "resumo": "Repositories I have used and recommend, with where I used each one and why.",
        "endereco": "/en/references/",
    },
    "en-about": {
        "titulo": "About Maycon",
        "blocos": ABOUT,
        "meta_titulo": None,
        "resumo": "Who Maycon is and what you will find on Maykcoisa: articles, product cases and personal projects.",
        "endereco": "/en/about/",
    },
}


def no(tipo, valor):
    if tipo == "quote":
        return {"direction": "ltr", "format": "", "indent": 0, "version": 1,
                "children": artigos.inline(valor), "type": "quote"}
    return artigos.bloco_lexical(tipo, valor, None)


def corpo_html(tipo, valor):
    if tipo == "quote":
        return f"<blockquote><p>{artigos.inline_html(valor)}</p></blockquote>"
    return artigos.bloco_html(tipo, valor, None)


def gravar(conn, autor, slug, pagina):
    blocos = pagina["blocos"]
    lexical = json.dumps({"root": {"children": [no(t, v) for t, v in blocos], "direction": "ltr",
                                   "format": "", "indent": 0, "type": "root", "version": 1}},
                         ensure_ascii=False)
    corpo = "\n".join(corpo_html(t, v) for t, v in blocos)
    agora = artigos.atual()
    linha = conn.execute("select id from posts where slug = ? and type = 'page'", (slug,)).fetchone()
    if linha:
        post_id = linha[0]
        conn.execute("update posts set title = ?, lexical = ?, html = ?, updated_at = ? where id = ?",
                     (pagina["titulo"], lexical, corpo, agora, post_id))
    else:
        post_id = secrets.token_hex(12)
        conn.execute(
            """
            insert into posts (
                id, uuid, title, slug, mobiledoc, lexical, html, comment_id, plaintext,
                feature_image, featured, type, status, locale, visibility,
                email_recipient_filter, created_at, updated_at, published_at, published_by,
                custom_excerpt, auto_excerpt, reading_time, show_title_and_feature_image
            ) values (?,?,?,?,NULL,?,?,?,'',NULL,0,'page','published',NULL,'public',
                      'all',?,?,?,?,NULL,'',NULL,1)
            """,
            (post_id, str(uuid.uuid4()), pagina["titulo"], slug, lexical, corpo, post_id,
             agora, agora, agora, autor))
        conn.execute("insert into posts_authors (id, post_id, author_id, sort_order) values (?,?,?,0)",
                     (secrets.token_hex(12), post_id, autor))
    if not conn.execute("select id from posts_meta where post_id = ?", (post_id,)).fetchone():
        conn.execute("insert into posts_meta (id, post_id) values (?,?)", (secrets.token_hex(12), post_id))
    if pagina.get("endereco"):
        conn.execute("update posts set canonical_url = ? where id = ?",
                     (f"__GHOST_URL__{pagina['endereco']}", post_id))
    conn.execute("update posts_meta set meta_title = ?, meta_description = ? where post_id = ?",
                 (pagina["meta_titulo"], pagina["resumo"], post_id))
    print(f"página: {pagina.get('endereco', f'/{slug}/')}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--banco", required=True, help="caminho do ghost.db que recebe as páginas")
    banco = os.path.abspath(parser.parse_args().banco)
    if not os.path.exists(banco):
        sys.exit(f"Banco não encontrado em {banco}")
    shutil.copy2(banco, banco.replace(".db", "-antes-das-paginas.db"))
    conn = sqlite3.connect(banco)
    autor = artigos.id_autor(conn)
    for slug, pagina in PAGINAS.items():
        gravar(conn, autor, slug, pagina)
    conn.commit()
    conn.close()


if __name__ == "__main__":
    main()

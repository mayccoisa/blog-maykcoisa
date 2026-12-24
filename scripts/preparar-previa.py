"""Monta a prévia do site novo em ghost/previa/, sem tocar no blog em uso.

Uso:
    python scripts/preparar-previa.py
    docker compose -f ghost/compose.previa.yaml up -d     # http://localhost:2370

Copia o conteúdo do Ghost local, tira do ar os artigos de exemplo, troca o menu
e importa os cases e as páginas Portfólio e Sobre, nos dois idiomas.
Rodar de novo refaz a prévia do zero a partir do blog atual.

Para levar o mesmo conteúdo ao blog em uso (para o Ghost e guarda uma cópia do banco):
    python scripts/preparar-previa.py --no-blog
    .\\scripts\\instalar-tema.ps1 -SemReiniciar
    docker compose -f ghost/compose.yaml up -d
"""

import argparse
import datetime
import json
import os
import shutil
import sqlite3
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGEM = os.path.join(RAIZ, "ghost", "content")
PREVIA = os.path.join(RAIZ, "ghost", "previa")
COMPOSE = os.path.join(RAIZ, "ghost", "compose.previa.yaml")
COMPOSE_BLOG = os.path.join(RAIZ, "ghost", "compose.yaml")
EXEMPLOS = (
    "da-ideia-ao-primeiro-projeto-com-ia", "um-setup-que-trabalha-a-seu-favor",
    "desligar-tambem-faz-parte-do-processo", "aprender-so-por-curiosidade",
)
MENU = [
    {"label": "Início", "url": "/"},
    {"label": "Portfólio", "url": "/portfolio/"},
    {"label": "Projetos", "url": "/projetos/"},
    {"label": "Referências", "url": "/referencias/"},
    {"label": "Sobre", "url": "/sobre/"},
]
DESCRICAO = "Portfólio e blog de Maycon Rocha, Product Manager: cases, projetos e artigos sobre produto."
# O menu do inglês é a navegação secundária do Ghost
MENU_EN = [
    {"label": "Home", "url": "/en/"},
    {"label": "Portfolio", "url": "/en/portfolio/"},
    {"label": "Projects", "url": "/en/projects/"},
    {"label": "References", "url": "/en/references/"},
    {"label": "About", "url": "/en/about/"},
]


def aplicar(banco):
    """Tira os exemplos do ar, troca menus e descrição, e importa cases e páginas. O Ghost precisa estar parado."""
    conteudo = os.path.dirname(os.path.dirname(banco))
    shutil.copy2(os.path.join(RAIZ, "ghost", "routes.yaml"), os.path.join(conteudo, "settings", "routes.yaml"))
    conn = sqlite3.connect(banco)
    conn.executemany("update posts set status = 'draft' where slug = ?", [(s,) for s in EXEMPLOS])
    for chave, menu in (("navigation", MENU), ("secondary_navigation", MENU_EN)):
        conn.execute("update settings set value = ? where key = ?", (json.dumps(menu, ensure_ascii=False), chave))
    conn.execute("update settings set value = ? where key = 'description'", (DESCRICAO,))
    # Sem isto o Ghost põe ?ref=localhost no fim dos links externos
    conn.execute("update settings set value = 'false' where key = 'outbound_link_tagging'")
    conn.commit()
    conn.close()
    for script in ("importar-cases.py", "atualizar-paginas.py"):
        subprocess.run([sys.executable, os.path.join(RAIZ, "scripts", script), "--banco", banco], check=True)


def copiar_banco(origem, destino):
    """Cópia pelo próprio SQLite: segura mesmo com o blog em uso ligado."""
    de = sqlite3.connect(f"file:{origem}?mode=ro", uri=True)
    para = sqlite3.connect(destino)
    de.backup(para)
    para.close()
    de.close()


def montar_previa():
    subprocess.run(["docker", "compose", "-f", COMPOSE, "stop"], check=True)
    os.makedirs(os.path.join(PREVIA, "data"), exist_ok=True)
    os.makedirs(os.path.join(PREVIA, "themes", "mayccoisa"), exist_ok=True)
    for pasta in ("images", "files", "media", "settings"):
        if os.path.isdir(os.path.join(ORIGEM, pasta)):
            shutil.copytree(os.path.join(ORIGEM, pasta), os.path.join(PREVIA, pasta), dirs_exist_ok=True)
    banco = os.path.join(PREVIA, "data", "ghost.db")
    if os.path.exists(banco):
        os.remove(banco)
    copiar_banco(os.path.join(ORIGEM, "data", "ghost.db"), banco)
    aplicar(banco)


def aplicar_no_blog():
    subprocess.run(["docker", "compose", "-f", COMPOSE_BLOG, "stop"], check=True)
    banco = os.path.join(ORIGEM, "data", "ghost.db")
    copia = os.path.join(ORIGEM, "data", f"ghost-backup-portfolio-{datetime.datetime.now():%Y%m%d-%H%M%S}.db")
    copiar_banco(banco, copia)
    print(f"Backup: {copia}")
    aplicar(banco)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-blog", action="store_true",
                        help="aplica no Ghost em uso, com cópia do banco antes")
    if parser.parse_args().no_blog:
        aplicar_no_blog()
    else:
        montar_previa()


if __name__ == "__main__":
    main()

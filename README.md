# Blog Maykcoisa

Codigo-fonte do blog: tema Ghost, scripts locais e documentacao.

O site publicado vive em <https://blog.maykcoisa.com.br/> e e gerado a
partir do Ghost local com `node scripts/exportar-estatico.mjs`.

> O Ghost roda somente na maquina local (Docker + SQLite). GitHub Pages serve
> arquivos estaticos, entao o site publicado e um retrato do conteudo no momento
> do export. Para publicar um artigo novo: rode o export e envie a branch
> `gh-pages`.

## Estrutura

```
theme/mayccoisa/     Tema do Ghost (fonte)
scripts/             Inicializador local, instalador do tema, export estatico
ghost/compose.yaml   Ghost 6 em Docker
conteudo/cases/      Textos (pt e en), imagens e diagramas dos cases do portfolio
docs/                Direcao do blog, artigos de exemplo e capturas
visual/              Previa visual estatica da direcao aprovada
```

## Rodando localmente

```powershell
.\scripts\Iniciar-Blog.ps1     # sobe o Ghost em http://localhost:2368
```

### Prévia do site com o portfólio

Roda separado do blog em uso, numa cópia do conteúdo em `ghost/previa/`.

```powershell
python scripts/preparar-previa.py
docker compose -f ghost/compose.previa.yaml up -d     # http://localhost:2370
```

Os cases entram por `scripts/importar-cases.py`, a partir de `conteudo/cases/`.
O destaque da página inicial é o post marcado como destaque no Ghost.

### Português e inglês

O endereço define o idioma: tudo em `/en/` é inglês. As rotas ficam em
`ghost/routes.yaml`, que o Ghost lê em `content/settings/routes.yaml` ao iniciar.

- **Textos:** cases em `conteudo/cases/pt.json` e `en.json`; artigos em
  `conteudo/artigos/<slug>/artigo.py` e `artigo.en.py`.
- **Páginas:** `page-<slug>.hbs` e `page-en-<slug>.hbs`; as listas têm um arquivo
  `-en.hbs` ao lado do original. A Sobre fica em `scripts/atualizar-paginas.py`.
- **Seletor de idioma:** duas versões do mesmo texto dividem o assunto interno
  `#par-<slug>`, e a versão em inglês leva também `#en`. Texto sem par leva o
  leitor para a página inicial do outro idioma.
- **Menu em inglês:** é a navegação secundária do Ghost.

## Publicando

```powershell
node scripts/exportar-estatico.mjs
```

Gera `dist-pages/` com o site pronto. Depois, envie essa pasta para a branch
`gh-pages` deste repositorio. Dominio, DNS e detalhes em [docs/publicacao.md](docs/publicacao.md).

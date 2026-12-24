/* Troca de tema, títulos de mês e filtro por tipo da linha do tempo. */
(function () {
    'use strict';

    var raiz = document.documentElement;
    var botao = document.querySelector('[data-tema]');
    if (!botao) return;
    var rotulos = raiz.lang === 'en'
        ? { escuro: 'Use dark theme', claro: 'Use light theme' }
        : { escuro: 'Usar tema escuro', claro: 'Usar tema claro' };

    function refletir() {
        var claro = raiz.getAttribute('data-theme') === 'claro';
        botao.setAttribute('aria-label', claro ? rotulos.escuro : rotulos.claro);
        document.querySelector('meta[name="theme-color"]').content = claro ? '#fffdf6' : '#0e0e12';
    }

    botao.addEventListener('click', function () {
        var claro = raiz.getAttribute('data-theme') !== 'claro';
        if (claro) raiz.setAttribute('data-theme', 'claro');
        else raiz.removeAttribute('data-theme');
        try {
            localStorage.setItem('tema', claro ? 'claro' : 'escuro');
        } catch (e) {
            /* sem armazenamento, a escolha vale só para esta página */
        }
        refletir();
    });

    refletir();
})();

(function () {
    'use strict';

    var area = document.querySelector('[data-linha-do-tempo]');
    var lista = area && area.querySelector('.linha-do-tempo');
    if (!lista) return;

    var linhas = Array.prototype.slice.call(lista.querySelectorAll('.linha'));
    var destaque = area.querySelector('.destaque');
    var botoes = Array.prototype.slice.call(area.querySelectorAll('[data-filtro]'));
    var total = area.querySelector('.filtros-total');

    var nomes = document.documentElement.lang === 'en'
        ? [' post', ' posts']
        : [' publicação', ' publicações'];

    function combina(item, filtro) {
        return filtro === 'tudo' || item.dataset.tipos.split(/\s+/).indexOf(filtro) !== -1;
    }

    /* Refaz os títulos de mês considerando só o que está visível */
    function agrupar() {
        lista.querySelectorAll('.mes').forEach(function (titulo) {
            titulo.remove();
        });
        var anterior = null;
        linhas.forEach(function (linha) {
            linha.classList.remove('fecha-mes');
            if (linha.hidden) return;
            if (!anterior || anterior.dataset.mes !== linha.dataset.mes) {
                var nome = linha.dataset.mesNome;
                var titulo = document.createElement('h2');
                titulo.className = 'mes';
                titulo.textContent = nome.charAt(0).toUpperCase() + nome.slice(1);
                lista.insertBefore(titulo, linha);
                if (anterior) anterior.classList.add('fecha-mes');
            }
            anterior = linha;
        });
        if (anterior) anterior.classList.add('fecha-mes');
    }

    function filtrar(filtro) {
        var visiveis = 0;
        linhas.concat(destaque || []).forEach(function (item) {
            item.hidden = !combina(item, filtro);
            if (!item.hidden) visiveis += 1;
        });
        botoes.forEach(function (botao) {
            botao.setAttribute('aria-pressed', String(botao.dataset.filtro === filtro));
        });
        if (total) total.textContent = visiveis + nomes[visiveis === 1 ? 0 : 1];
        agrupar();
    }

    agrupar();
    if (!botoes.length) return;

    botoes.forEach(function (botao) {
        botao.addEventListener('click', function () {
            var filtro = botao.dataset.filtro;
            filtrar(filtro);
            history.replaceState(null, '', filtro === 'tudo' ? location.pathname : '#' + filtro);
        });
    });
    botoes[0].parentNode.hidden = false;

    var inicial = location.hash.slice(1);
    if (botoes.some(function (botao) { return botao.dataset.filtro === inicial; })) filtrar(inicial);
})();

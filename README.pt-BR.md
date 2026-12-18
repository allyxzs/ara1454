<p align="center"><img src="assets/demo.gif" alt="ARA 1454 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1454 logo" width="120"></p>

# ARA 1454 — Atlas de Planetas Anões

**Plutão e os mundos pequenos numa prateleira violeta — tamanhos, órbitas e luas, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1454/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1454 é um atlas de Plutão e outros nove planetas anões / mundos pequenos grandes — Éris, Haumea, Makemake, Gonggong, Quaoar, Sedna, Ceres, Orcus e Salacia — com dados reais publicados e arredondados: diâmetro (km), semieixo maior (UA), período orbital (anos), luas conhecidas, ano de descoberta e região dinâmica. Filtra por região e diâmetro mínimo, ordena por diâmetro/distância/período/descoberta/nome, calcula o volume de cada mundo em relação à Terra e reporta estatísticas: maior mundo, diâmetro médio e mediano, total de luas, mundo mais distante e contagem por região.

- UI "prateleira de mundos pequenos": esferas dimensionadas pelo diâmetro sobre tábuas de prateleira agrupadas por região (cinturão de asteroides, plutinos, cinturão de Kuiper, disco disperso, destacados), clique num mundo para o cartão de detalhes, controle de filtro de diâmetro
- Dashboard escuro premium em vidro com neon violeta (`#c4b5fd`)
- Gráfico de diâmetros gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1454](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1454 demo
./bin/ara1454 demo --region kuiper --min-diameter 1000 --sort diameter --lang pt
./bin/ara1454 atlas exemplo/mundos.json
./bin/ara1454 grafico assets/grafico.svg
./bin/ara1454 serve   # http://127.0.0.1:14540
make check
```

## Demo determinística

```text
ARA 1454 — Atlas de Planetas Anões (demo, 2026-12-18)
- Pluto        2377 km    39.48 AU    247.9 yr  moons 5  1930  plutino
- Eris         2326 km     67.8 AU      558 yr  moons 1  2005  disco disperso
- Haumea       1560 km     43.2 AU      284 yr  moons 2  2004  cinturão de Kuiper
- Makemake     1430 km     45.4 AU      305 yr  moons 1  2005  cinturão de Kuiper
- Gonggong     1230 km     67.4 AU      554 yr  moons 1  2007  disco disperso
- Quaoar       1090 km     43.7 AU      288 yr  moons 1  2002  cinturão de Kuiper
- Sedna         995 km      506 AU    11400 yr  moons 0  2003  destacado
- Ceres         940 km     2.77 AU      4.6 yr  moons 0  1801  cinturão de asteroides
- Orcus         910 km     39.4 AU      245 yr  moons 1  2004  plutino
- Salacia       846 km     42.2 AU      274 yr  moons 1  2004  cinturão de Kuiper
10 worlds · largest Pluto 2377 km · mean 1370.4 km · moons 13 · farthest Sedna 506 AU
```

## Exemplo de entrada

Veja [`exemplo/mundos.json`](exemplo/mundos.json) — os mesmos dez mundos com valores publicados aproximados (data de referência 2026-12-18), totalmente offline. Cada mundo tem `name`, `diameter_km`, `semi_major_au`, `period_years`, `moons`, `discovery_year` e `region` (`asteroid_belt`, `plutino`, `kuiper`, `scattered` ou `detached`).

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1454","porta":14540}` |
| GET | `/api/demo` | atlas demo determinístico |
| POST | `/api/atlas` | analisa `{"worlds":[...], "region":..., "min_diameter_km":..., "sort":...}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:14540`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Diâmetros, órbitas e contagens de luas são valores publicados aproximados e seguem sendo revisados com novas observações; Haumea não é esférico, então um único diâmetro é uma simplificação, e o período de Sedna é especialmente incerto. Este atlas **não** substitui efemérides oficiais nem catálogos de pesquisa.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).

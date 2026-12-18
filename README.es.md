<p align="center"><img src="assets/demo.gif" alt="ARA 1454 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1454 logo" width="120"></p>

# ARA 1454 — Atlas de Planetas Enanos

**Plutón y los mundos pequeños en una estantería violeta — tamaños, órbitas y lunas, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1454/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1454 es un atlas de Plutón y otros nueve planetas enanos / mundos pequeños grandes — Eris, Haumea, Makemake, Gonggong, Quaoar, Sedna, Ceres, Orcus y Salacia — con datos reales publicados y redondeados: diámetro (km), semieje mayor (UA), período orbital (años), lunas conocidas, año de descubrimiento y región dinámica. Filtra por región y diámetro mínimo, ordena por diámetro/distancia/período/descubrimiento/nombre, calcula el volumen de cada mundo respecto a la Tierra y reporta estadísticas: mundo mayor, diámetro medio y mediano, total de lunas, mundo más lejano y conteo por región.

- UI "estantería de mundos pequeños": esferas dimensionadas por el diámetro sobre tablas de estantería agrupadas por región (cinturón de asteroides, plutinos, cinturón de Kuiper, disco disperso, separados), haz clic en un mundo para su ficha de detalles, control de filtro de diámetro
- Panel oscuro premium de cristal con neón violeta (`#c4b5fd`)
- Gráfico de diámetros generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1454](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1454 demo
./bin/ara1454 demo --region kuiper --min-diameter 1000 --sort diameter --lang es
./bin/ara1454 atlas exemplo/mundos.json
./bin/ara1454 grafico assets/grafico.svg
./bin/ara1454 serve   # http://127.0.0.1:14540
make check
```

## Demo determinista

```text
ARA 1454 — Atlas de Planetas Enanos (demo, 2026-12-18)
- Pluto        2377 km    39.48 AU    247.9 yr  moons 5  1930  plutino
- Eris         2326 km     67.8 AU      558 yr  moons 1  2005  disco disperso
- Haumea       1560 km     43.2 AU      284 yr  moons 2  2004  cinturón de Kuiper
- Makemake     1430 km     45.4 AU      305 yr  moons 1  2005  cinturón de Kuiper
- Gonggong     1230 km     67.4 AU      554 yr  moons 1  2007  disco disperso
- Quaoar       1090 km     43.7 AU      288 yr  moons 1  2002  cinturón de Kuiper
- Sedna         995 km      506 AU    11400 yr  moons 0  2003  separado
- Ceres         940 km     2.77 AU      4.6 yr  moons 0  1801  cinturón de asteroides
- Orcus         910 km     39.4 AU      245 yr  moons 1  2004  plutino
- Salacia       846 km     42.2 AU      274 yr  moons 1  2004  cinturón de Kuiper
10 worlds · largest Pluto 2377 km · mean 1370.4 km · moons 13 · farthest Sedna 506 AU
```

## Ejemplo de entrada

Mira [`exemplo/mundos.json`](exemplo/mundos.json) — los mismos diez mundos con valores publicados aproximados (fecha de referencia 2026-12-18), totalmente sin conexión. Cada mundo tiene `name`, `diameter_km`, `semi_major_au`, `period_years`, `moons`, `discovery_year` y `region` (`asteroid_belt`, `plutino`, `kuiper`, `scattered` o `detached`).

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1454","porta":14540}` |
| GET | `/api/demo` | atlas demo determinista |
| POST | `/api/atlas` | analiza `{"worlds":[...], "region":..., "min_diameter_km":..., "sort":...}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:14540`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Diámetros, órbitas y conteos de lunas son valores publicados aproximados y siguen revisándose con nuevas observaciones; Haumea no es esférico, así que un único diámetro es una simplificación, y el período de Sedna es especialmente incierto. Este atlas **no** sustituye efemérides oficiales ni catálogos de investigación.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).

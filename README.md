# fkaworld-mag

Quelle von [fka.world](https://fka.world/), dem Linktree von VO (@asapvo), gestaltet als Mitarbeitendengespräch-Formular (MAG).
Ein Klick aufs fka-Logo schaltet in den Dunkelmodus.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `design/Main.dc.html` | Design-Quelle (Claude-Design-Artboard) |
| `export.py` | baut daraus die statische Seite, mit Bio, Links und strukturierten Angaben (schema.org) |
| `public/` | die fertige Seite: `index.html`, `llms.txt`, `og.png` |

## Bauen

```
python -I export.py design/Main.dc.html
```

Schreibt `public/index.html` und `public/llms.txt` neu (und als Nebenprodukt `asapvo-mag.zip`).
Bio und Links stehen oben in `export.py`.

## Deploy

Das Repo ist mit dem Vercel-Projekt verbunden: Jeder Push auf `main` geht live auf fka.world.
Vercel baut nichts, es liefert `public/` unverändert aus.

## Links

- [Instagram](https://www.instagram.com/asapvo/)
- [YouTube](https://www.youtube.com/@asapvoFKA)
- [Spotify](https://open.spotify.com/artist/0cov2eK8LSsUSYS1qZYFkT)
- [Apple Music](https://music.apple.com/artist/vo/1403843546)
- [Bandcamp](https://yangboys.bandcamp.com/)

# thetribe
## A/B-Test „immer“ gegen „Freitag“ (seit 22.12.2026)
50/50 pro Gerät (`tribe_ab1`), beide Fassungen stehen in `index.html` (`.v-f` / `.v-i`).
- `freitag` = bisherige Fassung, PostHog `landing_variant` `v9-story-duo`
- `immer` = „Bock rauszugehen, aber keiner hat Zeit?“ → „Bei uns geht immer wer mit.“ → „Komm mit, wann du willst.“, `landing_variant` `v10-immer`
- Ansehen ohne Zuteilung: `?ab=immer` / `?ab=freitag`. PostHog-Eigenschaft `ab`.
- Messgröße: `tribe_intro_join` pro Besuch, dazu `tribe_intro_open`.

Stand 22.12.2026 abends: `?ab=freitag` = Original vom 21.12. (alle drei Videos ws-collage / ws-mix / ws-jungs, unverändert lassen). `?ab=immer` = ein Film über alle drei Storys (`film1–3.mp4`, gebaut mit `tools/film.py`). Vergleich zählt ab 23.12.2026.

Schwaches Netz (22.12.2026): je Story liegt ein 1–5-KB-Bild direkt im HTML (`.vor`), darüber `film*-mini.webp`, darüber der Film. Schriften blockieren den Aufbau nicht mehr, Story 1 ist ohne Skript sichtbar. Gilt für beide Fassungen, Aussehen nach dem Laden unverändert.

## Direkter Beitritt ohne Zwischenfenster (Maik, 23.12.2026, live 19:57 Uhr)
Der Knopf öffnet in beiden Fassungen (`immer` und `freitag`) sofort WhatsApp; Maiks Begrüßung steht als Sprechblase auf Bildschirm 3, die Vorstellungs-Vorlage hinter „Hilfe beim Vorstellen?“.
Auswertung: Der Test „immer gegen freitag“ zählt ab hier neu, nur Events mit PostHog-Eigenschaft `beitritt_weg = direkt`. Messgröße ist `whatsapp_cta_click` je Anzeigen-Besuch. `tribe_intro_open` heißt jetzt nur noch „Hilfe geöffnet“.
Vergleich vorher (16.12. bis 23.12., nur Anzeigen): 83 Besuche, 17 Fenster geöffnet, 11 Beitritts-Klicks (13 %).

## Chat vor WhatsApp zurück (Maik, 25.12.2026)
Der Knopf öffnet in beiden Fassungen wieder zuerst Maiks Begrüßungs-Chat, dort führt der Knopf in die Gruppe (Stand wie bis 23.12.2026, 19:57 Uhr). Grund: Mit direktem Beitritt kam vom 23. bis 25.12. bei 16 Anzeigen-Besuchern kein Beitritts-Klick, vorher waren es 11 bei 83.
Auswertung ab hier: PostHog-Eigenschaft `beitritt_weg = chat`. Messgröße bleibt `whatsapp_cta_click` je Anzeigen-Besuch.

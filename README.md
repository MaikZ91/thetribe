# thetribe
## A/B-Test „immer“ gegen „Freitag“ (seit 22.12.2026)
50/50 pro Gerät (`tribe_ab1`), beide Fassungen stehen in `index.html` (`.v-f` / `.v-i`).
- `freitag` = bisherige Fassung, PostHog `landing_variant` `v9-story-duo`
- `immer` = „Bock rauszugehen, aber keiner hat Zeit?“ → „Bei uns geht immer wer mit.“ → „Komm mit, wann du willst.“, `landing_variant` `v10-immer`
- Ansehen ohne Zuteilung: `?ab=immer` / `?ab=freitag`. PostHog-Eigenschaft `ab`.
- Messgröße: `tribe_intro_join` pro Besuch, dazu `tribe_intro_open`.

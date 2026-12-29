# Korta ner ett Magello-CV

Instruktionen är en Claude-skill i [skills/korta-cv](skills/korta-cv/SKILL.md). Installation beskrivs i [README.md](README.md).

## Till agenten

Ska du **korta ett CV**, följ `skills/korta-cv/SKILL.md` och den referensfil som den pekar ut.

Har du bara fått en länk hit, hämta filerna ordagrant, inte med ett verktyg som sammanfattar sidan:

- Kan du köra kommandon: klona `https://github.com/magello-group/cv-compact` till en tillfällig mapp och läs filerna där. Lägg CV:t i en annan mapp, utanför repot.
- Annars, för Markdown-CV:n: läs `SKILL.md` och `references/markdown.md` under `https://raw.githubusercontent.com/magello-group/cv-compact/main/skills/korta-cv/`.

Ska du **ändra i repot**:

- Instruktionerna finns bara i `skills/korta-cv/`. Kopiera dem inte hit, då glider versionerna isär.
- Höj `version` i `.claude-plugin/plugin.json` när skillen ändras, annars får kollegor som redan har installerat den ingen uppdatering.
- Testa med påhittade CV:n. Checka aldrig in riktiga, eftersom de innehåller personuppgifter och repot är publikt.

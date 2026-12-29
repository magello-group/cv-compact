# Korta ner ett Magello-CV

Instruktionen är en Claude-skill i [skills/cv-compact](skills/cv-compact/SKILL.md). Installation beskrivs i [README.md](README.md).

## Till agenten

Ska du **korta ett CV**, följ `skills/cv-compact/SKILL.md` och den referensfil som den pekar ut.

Har du bara fått en länk hit, hämta filerna ordagrant, inte med ett verktyg som sammanfattar sidan:

- Kan du köra kommandon: klona `https://github.com/magello-group/cv-compact` till en tillfällig mapp och läs filerna där. Lägg CV:t i en annan mapp, utanför repot.
- Annars, för Markdown-CV:n: läs `SKILL.md` och `references/markdown.md` under `https://raw.githubusercontent.com/magello-group/cv-compact/main/skills/cv-compact/`.

## Installera eller uppdatera skillen

När användaren ber dig installera eller uppdatera skillen, kör kommandona åt dem. De kan sakna vana vid terminalen, så be dem inte köra något själva.

Skillen finns i Magellos gemensamma marknadsplats `magello`, i repot `magello-group/magello-marketplace`.

Installera:

```bash
claude plugin marketplace add magello-group/magello-marketplace
claude plugin install cv-compact@magello
```

Uppdatera:

```bash
claude plugin marketplace update magello
claude plugin update cv-compact@magello
```

- Hittas inte `claude`, använd Claude-appens egen version i stället: `"$CLAUDE_CODE_EXECPATH" plugin ...` på Mac och i Git Bash, `& $env:CLAUDE_CODE_EXECPATH plugin ...` i PowerShell.
- Pekar `magello` på något annat än `magello-group/magello-marketplace` i `claude plugin marketplace list`, är det en äldre källa. Notera vilka plugins som slutar på `@magello` i `claude plugin list`, de försvinner med källan. Fråga om den får bytas. Kör sedan `claude plugin marketplace remove magello`, lägg till den nya och installera alla de noterade igen.
- Finns den gamla versionen `korta-cv@magello-cv` i `claude plugin list`, fråga om den får tas bort. Ta sedan bort den med `claude plugin uninstall korta-cv@magello-cv` och `claude plugin marketplace remove magello-cv`.
- Kontrollera med `claude plugin list` att `cv-compact@magello` är aktiv. Säg sedan att användaren ska starta en ny session och där kan bifoga ett CV och skriva "Korta ner det här CV:t".
- Går det inte, visa felmeddelandet. Ändra inga inställningar eller behörigheter för att komma runt det.
- I en molnsession hamnar installationen inte på användarens dator. Säg det och be dem starta en lokal session.

## Ändra i repot

- Instruktionerna finns bara i `skills/cv-compact/`. Kopiera dem inte hit, då glider versionerna isär.
- Marknadsplatsen finns i `magello-group/magello-marketplace`. Lägg ingen egen `marketplace.json` här, två med samma namn krockar.
- Höj `version` i `.claude-plugin/plugin.json` när skillen ändras, annars får kollegor som redan har installerat den ingen uppdatering.
- Testa med påhittade CV:n. Checka aldrig in riktiga, eftersom de innehåller personuppgifter och repot är publikt.

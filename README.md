# Korta ner långa Magello-CV:n med Claude

En Claude-skill som kortar ner långa konsult-CV:n, både antal sidor och filstorlek.

## Installera skillen cv-compact

**[Se instruktionsfilmen (87 sekunder, utan ljud)](film/installera-cv-compact.mp4)**

Välj ett av sätten. Resultatet blir detsamma.

### Installera i Claude-appen, utan terminal

1. Öppna Claude-appen på datorn och välj **Code**.
2. Starta en ny session på den egna datorn (lokalt, inte i molnet) och klistra in:

   ```text
   Installera skillen cv-compact. Följ avsnittet "Installera eller uppdatera skillen" i https://github.com/magello-group/cv-compact/blob/main/AGENTS.md
   ```

3. Godkänn när Claude frågar om det får köra kommandona.
4. Starta en ny session när Claude säger att det är klart.

### Installera med terminalen

```bash
claude plugin marketplace add magello-group/cv-compact
```

```bash
claude plugin install cv-compact@magello
```

### Uppdatera till en ny version

Klistra in i Claude-appen:

```text
Uppdatera skillen cv-compact. Följ avsnittet "Installera eller uppdatera skillen" i https://github.com/magello-group/cv-compact/blob/main/AGENTS.md
```

## Korta ner ett CV, steg för steg

1. Bifoga CV:t som PDF, eller klistra in det som Markdown, och skriv till exempel *Korta ner det här CV:t*.
2. Läs igenom resultatet innan det skickas till kund.

Vill du bara ha en mindre fil, skriv *Minska filstorleken på det här CV:t*.

### Använd instruktionen utan att installera

Skriv *Följ instruktionen i https://github.com/magello-group/cv-compact/blob/main/AGENTS.md och korta ner CV:t.*

## Vad som händer med ett CV i PDF

- Uppdrag från de senaste 10 åren behålls som de är.
- Äldre uppdrag visas på två rader: logotyp, kund, roll, årtal och en mening om vad konsulten gjorde.
- Utbildning, språk och övriga kompetenser behålls.
- Magellos utseende behålls och sidnumren räknas om.
- Bilder över 220 dpi räknas om till 150 dpi, så att filen blir mindre.

### Exempel: ett CV före och efter kortning

Exemplet är ett påhittat CV som har körts genom skriptet. Layouten efterliknar Magellos mall men är förenklad.

#### Före: 10 sidor med fullständiga uppdrag

![Påhittat CV före kortning, 10 sidor med ett eller två fullständiga uppdrag per sida](skills/cv-compact/assets/fore.png)

#### Efter: 5 sidor med äldre uppdrag i en kompakt lista

![Samma CV efter kortning, 5 sidor där äldre uppdrag står i en kompakt lista](skills/cv-compact/assets/efter.png)

#### Närbild: här börjar listan med äldre uppdrag

Kunder utan logotyp får initialer.

<img src="skills/cv-compact/assets/overgang.png" width="600" alt="Sida med ett fullständigt uppdrag överst och listan Tidigare uppdrag under">

## Vad som händer med ett CV i Markdown

- Claude frågar först om en jobbannons eller ett avrop ska styra vad som behålls, och om kompetenstaggarna ska optimeras.
- Beskrivningar kortas till högst 80 ord för de senaste 10 åren och högst 40 ord för äldre uppdrag.
- Stavfel rättas. Kunder, branscher, datum och roller ändras inte.

## Regler som gäller både PDF och Markdown

- Claude får inte hitta på något som inte står i originalet.
- Är CV:t fortfarande över 10 sidor frågar Claude om det ska kortas mer, och hur.

## Det här behöver du ha på datorn

- **PDF:** Claude Code, Python 3.11+ och Chrome eller Edge. CV:t ska vara i Magellos PDF-mall.
- **Markdown:** inget extra.

## Skydda personuppgifterna i CV:t

- Lägg aldrig upp CV:n i det här repot. De innehåller personuppgifter och repot är publikt.

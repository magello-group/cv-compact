# Korta ner långa Magello-CV:n med Claude

Långa konsult-CV:n är svåra att läsa och tunga att skicka. Den här skillen låter Claude korta ner dem, både antal sidor och filstorlek. De senaste uppdragen står kvar i sin helhet och de äldre blir en kompakt lista.

Claude behöver CV:t från Matchello, antingen som **PDF** eller som **Markdown**.

I exemplet nedan går ett påhittat CV från 10 till 5 sidor.

## Exempel: ett CV före och efter kortning

Exemplet är ett påhittat CV som har körts genom skriptet. Layouten efterliknar Magellos mall men är förenklad.

### Före: 10 sidor med fullständiga uppdrag

![Påhittat CV före kortning, 10 sidor med ett eller två fullständiga uppdrag per sida](skills/cv-compact/assets/fore.png)

### Efter: 5 sidor med äldre uppdrag i en kompakt lista

![Samma CV efter kortning, 5 sidor där äldre uppdrag står i en kompakt lista](skills/cv-compact/assets/efter.png)

### Närbild: här börjar listan med äldre uppdrag

Kunder utan logotyp får initialer.

<img src="skills/cv-compact/assets/overgang.png" width="600" alt="Sida med ett fullständigt uppdrag överst och listan Tidigare uppdrag under">

## Vad som händer med ett CV i PDF

- Uppdrag från de senaste 10 åren behålls som de är.
- Äldre uppdrag visas på två rader: logotyp, kund, roll, årtal och en mening om vad konsulten gjorde.
- Utbildning, språk och övriga kompetenser behålls.
- Magellos utseende behålls och sidnumren räknas om.
- Bilder över 220 dpi räknas om till 150 dpi, så att filen blir mindre.

## Vad som händer med ett CV i Markdown

- Claude frågar först om en jobbannons eller ett avrop ska styra vad som behålls, och om kompetenstaggarna ska optimeras.
- Beskrivningar kortas till högst 80 ord för de senaste 10 åren och högst 40 ord för äldre uppdrag.
- Stavfel rättas. Kunder, branscher, datum och roller ändras inte.

## Regler som gäller både PDF och Markdown

- Claude får inte hitta på något som inte står i originalet.
- Är CV:t fortfarande över 10 sidor frågar Claude om det ska kortas mer, och hur.

## Korta ner ett CV, steg för steg

1. Hämta CV:t från Matchello som PDF eller Markdown.
2. Bifoga PDF:en, eller klistra in Markdown-texten, och skriv till exempel *Korta ner det här CV:t*.
3. Läs igenom resultatet innan det skickas till kund.

Vill du bara ha en mindre fil, skriv *Minska filstorleken på det här CV:t*.

## Installera skillen

[![Spela instruktionsfilmen: Installera Magellos skills i Claude](https://raw.githubusercontent.com/magello-group/magello-marketplace/main/film/stillbild.png)](https://magello-group.github.io/magello-marketplace/film/installera-magellos-skills.mp4)

Klicka på bilden för att se hur du gör. Filmen är 58 sekunder, med musik.

### I Claude-appen

1. Öppna **Plugins** i sidomenyn. Välj **Add** och **Add marketplace**.
2. Klistra in adressen, slå på **Sync automatically** och klicka på **Sync**:

   ```text
   magello-group/magello-marketplace
   ```

   Det är listan över alla Magellos skills. Du lägger bara till den en gång.

3. Håll muspekaren över raden med cv-compact och klicka på **+**.
4. Starta en ny session.

### Med terminalen

```bash
claude plugin marketplace add magello-group/magello-marketplace
```

```bash
claude plugin install cv-compact@magello
```

### Uppdatera till en ny version

Med **Sync automatically** uppdateras skillen av sig själv. Det kräver att Claudes GitHub-app har åtkomst till repot. Annars väljer du **Check for updates** i marknadsplatsens meny under **Plugins**.

Har du installerat med terminalen, klistra in det här i en lokal session under **Code**:

```text
Uppdatera skillen cv-compact. Följ avsnittet "Installera eller uppdatera skillen" i https://github.com/magello-group/cv-compact/blob/main/AGENTS.md
```

### Använd instruktionen utan att installera

Skriv *Följ instruktionen i https://github.com/magello-group/cv-compact/blob/main/AGENTS.md och korta ner CV:t.*

### Det här behöver du ha på datorn

- **PDF:** Claude Code, Python 3.11+ och Chrome eller Edge. CV:t ska vara en PDF från Matchello.
- **Markdown:** inget extra. CV:t ska vara Markdown från Matchello.

## Skydda personuppgifterna i CV:t

- Lägg aldrig upp CV:n i det här repot. De innehåller personuppgifter och repot är publikt.

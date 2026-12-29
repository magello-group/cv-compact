# Korta ner Magello-CV:n

En instruktion som får Claude att korta ner långa konsult-CV:n. Allt finns i [AGENTS.md](AGENTS.md).

## Så använder du den

- Bifoga CV:t som PDF, eller klistra in det som Markdown, i Claude.
- Skriv: *Följ instruktionen i [AGENTS.md](AGENTS.md). och korta ner CV:t.*
- Läs igenom resultatet innan det skickas till kund.

## PDF in, ny PDF ut

- Uppdrag från de senaste 10 åren behålls som de är.
- Äldre uppdrag visas på två rader: logotyp, kund, roll, årtal och en mening om vad konsulten gjorde.
- Utbildning, språk och övriga kompetenser behålls.
- Magellos utseende behålls och sidnumren räknas om.

## Markdown in, Markdown ut

- Claude frågar först om en jobbannons eller ett avrop ska styra vad som behålls, och om kompetenstaggarna ska optimeras.
- Beskrivningar kortas till högst 80 ord för de senaste 10 åren och högst 40 ord för äldre uppdrag.
- Stavfel rättas. Kunder, branscher, datum och roller ändras inte.

## Gäller båda

- Claude får inte hitta på något som inte står i originalet.
- Är CV:t fortfarande över 10 sidor frågar Claude om det ska kortas mer, och hur.

## Krav

- **PDF:** Claude Code, Python 3.10+ och Chrome eller Edge. CV:t ska vara i Magellos PDF-mall.
- **Markdown:** inget extra.

## Viktigt

- Lägg aldrig upp CV:n i det här repot. De innehåller personuppgifter.

# Aura Padel Club – bibbia della serie

## Obiettivo
Francesco Aura eredita l'Aura Padel Club, un circolo abbandonato con 1 campo distrutto.
Episodio dopo episodio, con le scelte dei follower (A o B nei commenti), deve trasformarlo
nel miglior club della zona: **7 campi**, soci, torneo, bar, maestro.

## Personaggi
- **Francesco Aura** (protagonista, ~30 anni, moro, capelli mossi, barba corta, atletico).
  Immagine di riferimento: Supermetrics upload_ref upl_59YaH5OhWD_Fr3XM7eHZsQ.
- **Vittorio Lanza** (antagonista, inventato): imprenditore ricco, ~55 anni, abito elegante,
  orologio d'oro, sorriso falso. Proprietario del **Lanza Padel Arena**, il club di lusso
  rivale. Continua a offrire soldi per comprare l'Aura Padel Club e prova a fregarlo
  (offerte trappola, soffia i maestri, sabota eventi).
  Immagine di riferimento: Supermetrics upload_ref upl_UDoNWKSL53AbfBTQvPehmw.
- **Nino** (dall'ep. 2): il vecchio maestro del circolo, ~65 anni. Descrizione fissa nei prompt:
  "Nino, an old Italian padel coach around 65 with short white hair, white moustache, wiry build,
  wearing a vintage red tracksuit".
- Descrizioni fisse usate nei prompt (ep. 2): Francesco = "a handsome Italian man around 30 with dark
  wavy hair, short beard, athletic build, wearing a blue polo shirt and white padel shorts"; Lanza =
  "a wealthy Italian man around 55 with grey hair slicked back, tanned skin, dark tailored suit, gold
  watch, fake smile".

## Struttura di ogni episodio (Reel 20-30 s)
1. Gancio nei primi 2 secondi (problema o colpo di scena).
2. Cosa è successo dopo la scelta dei follower dell'episodio precedente.
3. Progresso del club (contatore: "Campi: X/7").
4. Spesso un'interferenza di Lanza.
5. Bivio finale: "A: … / B: … – commenta A o B".

## Contatore campi
| Episodio | Campi | Note |
|---|---|---|
| 1 | 0/7 (1 distrutto) | Pubblicato 12/12 (media 18125071996741590, vidIQ studio_84a92580). Francesco eredita, Lanza vuole comprare. Scelta: A rimetto a nuovo da solo / B chiamo il vecchio maestro |
| 2 | 1/7 | Pubblicato 13/12 (media 18137126533688744, vidIQ studio_5f3fd2a1-3a5e-41a6-ab0f-4f503f0e64fd, 238 crediti con musica). Ep.1: 0 commenti, scelta decisa da me = B (vecchio maestro Nino). Nino e Francesco rifanno il primo campo; Lanza offre a Nino il triplo per passare al Lanza Padel Arena. Scelta: A sfido Lanza a una partita, se vinco Nino resta / B pareggio l'offerta con gli ultimi risparmi |
| 3 | 2/7 (vetri del 2° campo in frantumi) | Pubblicato 15/12 (media 18292475794292764, vidIQ studio_85a4a81d-8f5a-43a1-a35c-eec52d465edc, 244 crediti con musica e controlli). Ep.2: 0 commenti, scelta decisa da me = A (sfida a Lanza). Lanza manda in campo due professionisti in nero; posta: campo nuovo contro il club. Francesco e Nino vincono con uno smash, Nino resta, Lanza paga il 2° campo; la mattina dopo i vetri sono in frantumi. Scelta: A tendo una trappola a Lanza / B lo affronto davanti a tutti |

## Note di qualità (feedback utente dopo ep. 1)
- L'utente vuole molto più qualità: niente scritte invadenti, tutto in italiano, più coinvolgente.
- Ep.1 limiti: stessa voce per Francesco e Lanza, 18 s, poca azione di padel.
- Dagli episodi successivi: voci diverse per ogni personaggio, storyboard da approvare prima del render,
  scene di gioco vere, musica, gancio nel primo secondo, cliffhanger finale. (Sostituito: vedi "Stile scelto".)

## Stile scelto (dall'ep. 2)
- vidIQ, look "anime" (Clean modern anime) su MiniMax H3, video a più scene. Test: studio_9b04ac2f (piaciuto).
- Il look non accetta immagini di riferimento: descrivere sempre i personaggi con le stesse parole.
- Azioni di padel REALISTICHE: rete al centro, giocatori nei due lati opposti; lo smash parte dal proprio
  lato e la palla atterra nel campo AVVERSARIO (o esce "por tres" oltre il vetro avversario). Specificarlo
  in ogni prompt con avversari visibili. Movimenti credibili, niente fisica impossibile.
- Alternare scene d'azione senza battute (non vengono tagliate) a scene di dialogo; 30-40 s effettivi.

## Produzione automatica
- Attività programmata "Episodio Aura Padel Club": a giorni alterni alle 16:35 (Europe/Rome).
- Tetto: massimo 250 crediti vidIQ per episodio (quota prima di avviare).
- Note tecniche (ep. 2): quoteOnly con `scenes` non restituisce prezzo; la chiamata senza quoteOnly
  (senza startWhole) non avvia nulla sopra 120 crediti e dà il prezzo + planId. Costi: MiniMax H3 768p
  ~6 crediti/s, musica 25, montaggio (vidiq_compose) 9 per 34 s. Musica a volume 0.35 sotto i dialoghi.
- Windsor: i commenti si leggono con i campi media_id + comment_text; se media_comments_count è 0
  non ci sono righe di commenti.
- Battute (ep. 3): massimo ~5,5 s / 12 parole per scena, altrimenti la richiesta viene rifiutata. In scene da 6 s
  restare sotto le 9-10 parole: nell'ep. 3 la fine di due battute è stata tagliata ("il club è mio", "due campi").
  Usare scene da 7 s per i dialoghi più lunghi.
- Controllo prima di pubblicare: trascrizione con vidiq_edit_media transcribe_media (1 credito), meglio sulle
  singole scene prima del montaggio; i video vidIQ non si scaricano dalla shell.

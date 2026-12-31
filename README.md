# Apocalypssia Light (utility non ufficiale)

Apocalypssia è un modpack di Truyty. Questo repository contiene solo script e istruzioni, non i JAR, gli asset o il modpack originale (All Rights Reserved).

- Minecraft Java **1.20.1**
- Forge **47.4.29**
- Apocalypssia **5.39**: [versione originale su CurseForge](https://www.curseforge.com/minecraft/modpacks/apocalypssia/files/10436277)

## Linux: installazione passo per passo

### 1. Installa il modpack

1. Scarica [Prism Launcher per Linux](https://prismlauncher.org/download/linux/) e aprilo.
2. Aggiungi il tuo account Microsoft con Minecraft Java.
3. Clicca **Add Instance** (Aggiungi istanza).
4. Scegli **CurseForge**, cerca **Apocalypssia** e seleziona la versione **5.39**. In alternativa scarica lo ZIP originale e seleziona **Import → Browse** per importarlo.
5. Attendi che l'installazione finisca. Se alcune mod richiedono download manuale, usa i link ufficiali mostrati da Prism.
6. Verifica in **Edit → Version** che Minecraft sia 1.20.1 e Forge 47.4.29; scegli Java 17 nelle impostazioni Java dell'istanza.
7. Non avviare ancora il gioco: completa il punto 2.

> Non basta estrarre lo ZIP esportato: `manifest.json` è un elenco di mod e `overrides` contiene le configurazioni, non necessariamente tutti i JAR.

### 2. Disattiva le mod client non necessarie

1. In Prism, fai clic destro sull'istanza Apocalypssia e apri la cartella di Minecraft (Minecraft Folder).
2. Apri **mods**. Controlla che contenga molti file `.jar`.
3. Cerca questi file e rinominali aggiungendo `.disabled` alla fine (non cancellarli):

| File | Motivo |
|---|---|
| `particular-1.20.1-Forge-1.6.3.jar` | Effetti decorativi; il server Light non carica il canale Particular. |
| `watermedia-3.0.4.jar` | Supporto video facoltativo; può rimanere con un launcher compatibile. |
| `watermedia_binaries-3.0.4.jar` | Binari di WaterMedia; disattivare insieme a WaterMedia se non serve il video. |

FancyMenu può mostrare un avviso per il video mancante; il menu rimane utilizzabile. Non disattivare le mod di gameplay o le loro dipendenze.

**Alternativa automatica (Linux e Windows)**

- Scarica [prepare_client.py](prepare_client.py) dal repository.
- Chiudi Minecraft. Apri il terminale nella cartella in cui hai scaricato lo script.
- Su Linux scrivi `python3 prepare_client.py ` (con uno spazio finale), poi trascina nel terminale la cartella di Minecraft che contiene `mods` e premi Invio. Esempio:
  ```bash
  python3 prepare_client.py "/home/mario/.local/share/PrismLauncher/instances/Apocalypssia/.minecraft"
  ```
- Su Windows usa `py prepare_client.py "C:\\percorso\\della\\cartella\\Minecraft"`.
- Con un launcher compatibile, puoi aggiungere `--keep-video` per disattivare solamente Particular. `--dry-run` mostra le modifiche, `--restore` ripristina i file.
- Lo script non scarica nulla e non cancella le mod. Non va eseguito nella cartella del server.

### 3. Avvia Minecraft

1. Apri il launcher, seleziona l'istanza Apocalypssia e clicca **Launch**.
2. Se il computer ha 16 GB di RAM, prova circa 6 GB per Minecraft e aumenta solo se necessario.
3. Se compare un errore memoria, controlla con `free -h` e `swapon --show` nel terminale: chiudi programmi pesanti e controlla la configurazione swap della tua distribuzione. Non modificare la swap senza verificare prima lo spazio libero.

### 4. Collegati a Tailscale (solo per un server privato che lo usa)

1. Apri Terminale su Linux.
2. Segui [l'installazione ufficiale di Tailscale per la tua distribuzione](https://tailscale.com/docs/install/linux).
3. Esegui `sudo tailscale up` e apri il link di accesso mostrato.
4. Accetta l'invito privato del proprietario del server. Non condividere l'invito pubblicamente.
5. Apri Minecraft → Multigiocatore → Aggiungi server. Come indirizzo inserisci quello IP Tailscale e la porta comunicati dal proprietario, per esempio `100.x.y.z:25567`.
6. Entra nel server. Il proprietario deve tenere avviati server e Tailscale.

## Se usi già TLauncher

Il modpack deve essere stato installato davvero (centinaia di JAR in `mods`). Non usare direttamente la cartella estratta dal manifest. Crea una copia indipendente della cartella di Minecraft dell’istanza già installata, ad esempio `/home/mario/Apocalypssia`. Applica il punto 2 a quella copia. In TLauncher apri **Impostazioni → Cartella → Sfoglia**, seleziona `/home/mario/Apocalypssia` e salva. Seleziona Forge 1.20.1 (47.4.29). Un launcher compatibile è comunque preferibile per evitare incompatibilità con le mod; non modificare i controlli di sicurezza delle mod.

## Windows

Importa lo stesso pack in Prism, applica il punto 2 nella cartella dell'istanza e avvia. Installa Tailscale da [tailscale.com/download](https://tailscale.com/download), accedi e accetta l'invito. Poi aggiungi l'indirizzo in Minecraft.

## Riduci anche lo ZIP originale (facoltativo)

1. Scarica l'originale 5.39 e [lighten.py](lighten.py).
2. Mettili nella stessa cartella.
3. Linux: `python3 lighten.py Apocalypssia-5.39.zip`. Windows: `py lighten.py Apocalypssia-5.39.zip`. Usa il nome esatto del file che hai scaricato.
4. Importa il nuovo `Apocalypssia-5.39-Light.zip`. Poi esegui il punto 2 dopo l'installazione.

Il primo script elimina soltanto un video non referenziato e la cache generata QuantifiedAPI. Mantiene manifest, 274 riferimenti alle mod e configurazioni rimanenti. Lo ZIP ridotto precedentemente verificato pesava 942.718.008 byte (originale 1.286.577.401). Il secondo script disattiva solo le tre mod opzionali individuate nella versione installata; non distribuisce JAR e non modifica il manifest. Lo spazio occupato dopo l'installazione è maggiore dello ZIP.

**Stato delle prove:** verificati i nomi dei file e le dipendenze del client originale; l'esclusione di Particular risponde all'errore Forge di incompatibilità rilevato. L'avvio del menu senza WaterMedia è riuscito su Windows. La connessione finale al server e l'avvio su Linux richiedono conferma in gioco.

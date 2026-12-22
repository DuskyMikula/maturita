# Maturitná práca – Učebná pomôcka (Postman a MikroTik REST API)

**Téma č. 16:** Vytvorte učebnú pomôcku – POSTMAN, Restapi Mikrotik  
**Konzultant:** Ing. Mojmír Vrana  

## Cieľ práce
Vytvoriť učebnú pomôcku zameranú na prácu s REST API rozhraním systému MikroTik RouterOS (bežiacom vo virtuálnom stroji MikroTik CHR) pomocou nástroja Postman a vlastného programu v jazyku Python.

## Štruktúra repozitára
- `dokumentacia/` – písomná časť maturitnej práce (Word dokument v školskej šablóne)
- `01-mikrotik-chr/` – postup inštalácie virtuálneho stroja MikroTik CHR, aktivácia REST API (HTTP/HTTPS) a základný `.rsc` skript
- `02-postman/` – exportovaná Postman kolekcia (`23` požiadaviek), súbor prostredia a návod na import
- `03-cvicenia-ip/` – praktické cvičenia s kontrolnými otázkami a skripty `ip_citanie.py`, `ip_sprava.py`
- `04-program-sluzby/` – modulárny Python program na automatickú konfiguráciu DHCP, Syslog a SNMP servera

## Postup prác (stav pred konzultáciou – cca 75–80 %)
- [x] Založenie repozitára a štruktúry projektu
- [x] Príprava šablóny písomnej časti práce
- [x] Rozšírenie teoretickej časti (porovnanie s WinBox/CLI/API, protokoly DHCP, Syslog, SNMP) a doplnenie literatúry
- [x] Postup inštalácie MikroTik CHR vo VirtualBoxe, aktivácia REST API (`www` / `www-ssl`) a základný skript
- [x] Zdokumentovanie REST API v Postmane (kolekcia JSON + prostredie JSON)
- [x] Praktické cvičenia 1 a 2 na zistenie, pridanie a úpravu IP adries (`ip_citanie.py`, `ip_sprava.py`)
- [x] Modulárny Python program na nastavenie DHCP, Syslog a SNMP servera (`04-program-sluzby/`)
- [ ] Doplnenie vlastných snímok obrazovky (VirtualBox, CHR terminál, Postman, overenie služieb) do dokumentácie
- [ ] Finálne otestovanie všetkých služieb proti reálnemu CHR cez HTTPS a uloženie ukážkových odpovedí do Postman kolekcie
- [ ] Dopracovanie Cvičenia 3 (`.proplist`), funkcie resetu konfigurácie (`DELETE`) v programe a finálneho znenia Záveru

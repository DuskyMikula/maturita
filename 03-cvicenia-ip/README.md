# Praktické cvičenia – správa IP adries cez REST API

Tento priečinok obsahuje pracovné postupy a Python skripty pre praktické cvičenia zamerané na čítanie, pridávanie, úpravu a mazanie IP adries na virtuálnom smerovači **MikroTik CHR**.

## Súbory v priečinku

- `ip_citanie.py` – skript pre Cvičenie 1 (načítanie a výpis všetkých IP adries cez `GET /rest/ip/address`)
- `ip_sprava.py` – skript pre Cvičenie 2 (interaktívna správa IP adries: `GET`, `PUT`, `PATCH`, `DELETE` vrátane ochrany správcovskej IP adresy)

---

## Cvičenie 1: Zistenie aktuálnych IP adries na smerovači

### Cieľ cvičenia
Zistiť všetky nakonfigurované IP adresy na smerovači MikroTik CHR, rozpoznať priradené sieťové rozhrania a získať interný identifikátor `.id` potrebný pre neskoršie zmeny.

### Postup v nástroji Postman
1. Vyberieme prostredie **MikroTik CHR – Lab** a otvoríme priečinok `02 - IP adresy`.
2. Odošleme požiadavku `GET {{base_url}}/rest/ip/address`.
3. Skontrolujeme HTTP stavový kód odpovede (`200 OK`) a štruktúru vráteného JSON poľa (`.id`, `address`, `interface`, `network`, `disabled`, `comment`).

### Postup v jazyku Python
V termináli spustíme skript (pred spustením nastavíme `PASSWORD` podľa svojho CHR):

```bash
python3 ip_citanie.py
```

### Kontrolné otázky pre žiakov
1. Aký HTTP stavový kód vráti smerovač pri úspešnom načítaní IP adries a čo znamená kód `401 Unauthorized`?
2. Na čo slúži atribút `.id` (napr. `*1`, `*2`) v JSON odpovedi a prečo nestačí poznať iba samotnú IP adresu?
3. Aký je rozdiel medzi poľom `address` a poľom `network` v odpovedi z `/rest/ip/address`?
4. Ako by sme v požiadavke `GET` obmedzili odpoveď iba na vybrané polia pomocou parametra `.proplist`?

---

## Cvičenie 2: Pridanie a úprava IP adresy cez REST API

### Cieľ cvičenia
Pochopiť rozdiel medzi vytvorením nového záznamu (metóda `PUT`) a čiastočnou úpravou existujúceho záznamu (metóda `PATCH`), overiť zmeny v termináli RouterOS a vyskúšať programové riešenie v Pythone.

### Postup v nástroji Postman
1. **Pridanie IP adresy (`PUT`):** Odošleme požiadavku `PUT {{base_url}}/rest/ip/address` s hlavičkou `Content-Type: application/json` a telom:

```json
{
  "address": "10.10.20.1/24",
  "interface": "ether2",
  "comment": "LAN siet"
}
```

2. Smerovač vráti stavový kód `201 Created` a v tele odpovede nové `.id` (napr. `*2`), ktoré si zapíšeme do premennej `address_id`.
3. **Úprava IP adresy (`PATCH`):** Odošleme požiadavku `PATCH {{base_url}}/rest/ip/address/*2` s telom:

```json
{
  "address": "10.10.30.1/24",
  "comment": "Upravena LAN siet"
}
```

4. Overíme zmenu v konzole MikroTik CHR príkazom `/ip address print`.

> **Upozornenie:** Nikdy nemeňte ani neodstraňujte IP adresu rozhrania `ether1` (`192.168.56.10/24`), cez ktoré komunikujete s REST API, inak dôjde k okamžitej strate spojenia so smerovačom.

### Postup v jazyku Python
```bash
python3 ip_sprava.py
```

V interaktívnom menu postupne vyskúšame možnosti `1` (výpis), `2` (pridanie adresy na `ether2`) a `3` (úprava pridanej adresy podľa jej `.id`).

### Kontrolné otázky pre žiakov
1. Aký je rozdiel medzi HTTP metódami `PUT` a `PATCH` v rozhraní MikroTik RouterOS v7 REST API?
2. Čo sa stane, ak pri požiadavke `PUT` alebo `PATCH` zabudneme nastaviť hlavičku `Content-Type: application/json`?
3. Prečo sa znak `*` v URL adrese `/rest/ip/address/*2` nesmie zakódovať na `%2A`?
4. Prečo skript `ip_sprava.py` pred úpravou alebo vymazaním kontroluje, či vybrané `.id` nepatrí správcovskej adrese `192.168.56.10`?

---

## Cvičenie 3 (rozpracované): Odstránenie IP adresy a filtrovanie odpovede

- [x] Implementovaná podpora pre `DELETE /rest/ip/address/{id}` v `ip_sprava.py` a Postman kolekcii
- [ ] Dopracovať samostatnú úlohu na filtrovanie záznamov cez query parametre (`?interface=ether2&.proplist=.id,address`)
- [ ] Doplniť ukážkové výstupy a vzorové riešenia kontrolných otázok pre učiteľa
- [ ] Doplniť snímky obrazovky z Postmanu a CHR terminálu pred a po zmene

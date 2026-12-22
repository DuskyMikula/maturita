from api_client import MikroTikClient
from dhcp_service import nakonfiguruj_dhcp, zobraz_stav_dhcp
from syslog_service import nakonfiguruj_syslog, zobraz_stav_syslog
from snmp_service import nakonfiguruj_snmp, zobraz_stav_snmp


def vypis_menu():
    print("\n==========================================")
    print("  MikroTik CHR – Konfiguracia sluzieb API ")
    print("==========================================")
    print("1 - Overit spojenie so smerovacom")
    print("2 - Nakonfigurovat DHCP server")
    print("3 - Nakonfigurovat Syslog server")
    print("4 - Nakonfigurovat SNMP server")
    print("5 - Nakonfigurovat vsetky sluzby naraz")
    print("6 - Zobrazit aktualny stav sluzieb")
    print("0 - Ukoncit program")


def spusti():
    client = MikroTikClient()

    while True:
        vypis_menu()
        volba = input("Vyber moznost: ").strip()

        if volba == "1":
            client.over_spojenie()
        elif volba == "2":
            nakonfiguruj_dhcp(client)
        elif volba == "3":
            nakonfiguruj_syslog(client)
        elif volba == "4":
            nakonfiguruj_snmp(client)
        elif volba == "5":
            if client.over_spojenie():
                vysledok_dhcp = nakonfiguruj_dhcp(client)
                vysledok_syslog = nakonfiguruj_syslog(client)
                vysledok_snmp = nakonfiguruj_snmp(client)
                print("\n--- Suhrn konfiguracie ---")
                print(f"DHCP:   {'OK' if vysledok_dhcp else 'CHYBA'}")
                print(f"Syslog: {'OK' if vysledok_syslog else 'CHYBA'}")
                print(f"SNMP:   {'OK' if vysledok_snmp else 'CHYBA'}")
        elif volba == "6":
            zobraz_stav_dhcp(client)
            zobraz_stav_syslog(client)
            zobraz_stav_snmp(client)
        elif volba == "0":
            print("Program ukonceny.")
            break
        else:
            print("Neplatna volba, zadajte cislo 0 az 6.")


if __name__ == "__main__":
    spusti()

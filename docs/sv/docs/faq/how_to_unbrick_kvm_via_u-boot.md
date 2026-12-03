# Så återställer du en obrukbar KVM via U-Boot {#how-to-unbrick-kvm-via-u-boot}

Om din KVM har blivit obrukbar på grund av egna projekt eller installation av fel firmware kanske den inte startar korrekt. I så fall kan du installera om firmwaren med hjälp av U-Boot-felsäkerhetsläget.

**Obs!:** GL-RMQ1 (Comet Q) stöder inte flashning av firmware via U-Boot. Återställ enheten via USB OTG. Se [Så återställer du en obrukbar KVM via USB OTG](../tutorials/how_to_unbrick_kvm_via_usb_otg.md).

## Modeller som stöds {#supported-models}

!!! note "Modeller som stöds"
    - GL-RM1 (Comet)
    - GL-RM1PE (Comet PoE)
    - GL-RM10 (Comet Pro)
    - GL-RM10RC (Comet 5G)
    - GL-RM4PE (Comet X)

!!! note "Modeller som inte stöds"
    - GL-RMQ1 (Comet Q)

## Förberedelser {#preparation}

- Förbered en stationär eller bärbar dator med en Ethernet-port. Om datorn saknar Ethernet-port behöver du en USB-Ethernet-adapter.
- En nätadapter (för KVM-enheten)
- Ett stift (för Reset-hålet)

## Steg för återställning {#unbrick-steps}

Följ stegen nedan noggrant för att undvika att återställningen misslyckas.

1. Ladda ned firmwaren från [hämtningscentret för KVM-firmware](https://dl.gl-inet.com/kvm){target="_blank"} till datorn.

2. Koppla bort strömmen från KVM-enheten. Anslut datorn till KVM-enhetens Ethernet-port.

3. Håll återställningsknappen intryckt och **slå samtidigt på KVM-enheten**. **Släpp knappen vid signalen som anges för din modell nedan.** Om enheten har en pekskärm väntar du på uppmaningen på skärmen.

    !!! note "Blinkmönster för lysdioden per enhetsmodell"

        - **Comet (GL-RM1)**: medan du håller in återställningsknappen blinkar den blå lysdioden 5 gånger. Släpp återställningsknappen efter de 5 blinkningarna, så lyser den blå lysdioden med fast sken.

        - **Comet PoE (GL-RM1PE)**: medan du håller in återställningsknappen blinkar den blå lysdioden 5 gånger. Släpp återställningsknappen efter de 5 blinkningarna, så lyser den blå lysdioden med fast sken.

        - **Comet Pro (GL-RM10)**: Håll återställningsknappen intryckt i cirka 5 sekunder medan du slår på KVM-enheten. Släpp knappen först när skärmen uppmanar dig till det. Enheten går då in i U-Boot-läge.

        - **Comet 5G (GL-RM10RC)**: Håll återställningsknappen intryckt i cirka 5 sekunder medan du slår på KVM-enheten. Släpp knappen först när skärmen uppmanar dig till det. Enheten går då in i U-Boot-läge.

        - **Comet X (GL-RM4PE)**: Håll återställningsknappen intryckt i cirka 5 sekunder medan du slår på KVM-enheten. Släpp knappen först när skärmen uppmanar dig till det. Enheten går då in i U-Boot-läge.

4. Ange datorns IP-adress manuellt till **192.168.1.2**. Se stegvisa instruktioner för olika operativsystem nedan.

    ??? "Windows 7 / Windows 10"

        1. Gå till **Control Panel** -> **Network and Internet** -> **Network and Sharing Center** -> **Change adapter settings**.

        2. Högerklicka på **Local Area Connection** -> **Properties**.

        3. Klicka på **Internet Protocol Version 4 (TCP/IPv4)** -> **Properties**.

        4. Ange **IP address** manuellt till `192.168.1.2`.

        5. Ange **Subnet mask** till `255.255.255.0`. Ange `192.168.1.1` i **Default gateway**.

            ![Egenskaper för IPv4](https://static.gl-inet.com/docs/kvm/faq/debrick/win7_set_ip.jpg){class="glboxshadow"}

        6. Du kan lämna den föredragna DNS-servern tom. Om den krävs anger du `192.168.1.1` eller `8.8.8.8`.

        7. Klicka på knappen **OK**.

    ??? "Windows 11"

        1. Öppna Inställningar.

        2. Klicka på **Network & Internet**.

        3. Klicka på fliken **Ethernet**.

            ![Ethernet i Windows 11](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet.png){class="glboxshadow"}

        4. Klicka på knappen **Edit** under avsnittet "IP assignment".

            ![Redigera Ethernet i Windows 11](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit1.png){class="glboxshadow"}

        5. Välj alternativet **Manual**.

            ![Redigera Ethernet i Windows 11](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit2.png){class="glboxshadow"}

        6. Slå på reglaget **IPv4**.

        7. Ange den statiska **IP address** till **192.168.1.2**.

            ![Redigera Ethernet i Windows 11](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit3.png){class="glboxshadow"}

        8. Ange **Subnet mask** till **255.255.255.0**. Ange `192.168.1.1` i **Gateway**.

        9. Du kan lämna den föredragna DNS-servern tom. Om den krävs anger du `192.168.1.1` eller `8.8.8.8`.

        10. Klicka på knappen **Save**.

    ??? "macOS"

        **Obs!:** Stegen visar macOS Big Sur 11. För en annan version väljer du din macOS-version på [Apple-supporten](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"}.

        1. Klicka på **Apple**-ikonen i skärmens övre vänstra hörn och välj **System Preferences**.

            ![Systeminställningar i macOS](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences.png){class="glboxshadow"}

        2. Klicka på **Network**.

            ![Nätverk i systeminställningarna i macOS](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences_network.png){class="glboxshadow"}

        3. Klicka på **Ethernet** till vänster, klicka sedan på listrutan bredvid **Configure IPv4** och välj **Manually**. Om du använder en USB-Ethernet-adapter kanske Ethernet inte visas, utan i stället namnet på USB-Ethernet-adaptern.

            ![Manuell IP-adress i macOS](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_1.png){class="glboxshadow"}

        4. Ange **IPv4 Address** till `192.168.1.2`, **Subnet Mask** till `255.255.255.0` och **Router** till `192.168.1.1`, och klicka sedan på knappen Apply i det nedre högra hörnet.

            ![Manuell IP-adress i macOS](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        I stegen nedan används Ubuntu 24.04 LTS Desktop som exempel.

        1. Öppna **Settings** -> **Network** och klicka på kugghjulet bredvid **Wired**.

            ![linux ip manually 1](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_1.png){class="glboxshadow"}

        2. Välj **IPv4** och ställ in **IPv4 Method** på **Manual**. Under **Addresses** anger du `192.168.1.2` i **Address** och `255.255.255.0` i **Netmask**.

            ![linux ip manually 2](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_2.png){class="glboxshadow"}

        3. Klicka på **Apply** och koppla från och återanslut den trådbundna anslutningen för att tillämpa ändringarna.

5. Gå till **http://192.168.1.1** i webbläsaren. Detta är U-Boots webbgränssnitt.

    ![U-Boots webbgränssnitt](https://static.gl-inet.com/docs/kvm/faq/debrick/uboot_ui.png){class="glboxshadow" width="700"}

    !!! Note

        - Om du inte kan öppna U-Boots webbgränssnitt kontrollerar du om en VPN- eller proxytjänst körs på datorn och inaktiverar den vid behov.

        - Webbgränssnittet kan variera beroende på tillverkningsdatum och U-Boot-version. Av säkerhetsskäl tillhandahåller vi för närvarande inga separata uppgraderingar för U-Boot.

6. Klicka på **Choose file** och välj firmwarefilen. Klicka sedan på knappen **Update firmware**.

7. Vänta i cirka 3 minuter. **Stäng INTE av KVM-enheten under uppdateringen.** KVM-enheten startar om automatiskt när firmwaren har installerats.

8. Återställ de IP-inställningar på datorn som du gjorde i steg 4.

9. Koppla bort Ethernet-kabeln mellan datorn och KVM-enheten och anslut sedan KVM-enheten till en nätverkskälla (t.ex. en router eller en nätverksswitch) med Ethernet-kabeln eller via Wi-Fi.

    Vänta i cirka 1 minut så att KVM-enheten hinner få internetåtkomst. Därefter kan du komma åt din KVM igen.

    **Obs!** Konfigurationsinställningarna behålls i regel. De återställs dock till standardvärdena om det var ett konfigurationsfel som orsakade systemfelet som krävde återställningen.

---

Har du fortfarande frågor? Besök vårt [communityforum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.

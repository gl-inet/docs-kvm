# Een gebrickte KVM herstellen via U-Boot {#how-to-unbrick-kvm-via-u-boot}

Als uw KVM door een doe-het-zelfproject of het flashen van verkeerde firmware gebrickt is, start het apparaat mogelijk niet meer goed op. In dat geval kunt u de firmware opnieuw installeren met de U-Boot-failsafe.

**Opmerking:** De GL-RMQ1 (Comet Q) ondersteunt het flashen van firmware via U-Boot niet. Herstel de KVM via USB OTG. Zie [Een gebrickte KVM herstellen via USB OTG](../tutorials/how_to_unbrick_kvm_via_usb_otg.md).

## Ondersteunde modellen {#supported-models}

!!! note "Ondersteunde modellen"
    - GL-RM1 (Comet)
    - GL-RM1PE (Comet PoE)
    - GL-RM10 (Comet Pro)
    - GL-RM10RC (Comet 5G)
    - GL-RM4PE (Comet X)

!!! note "Niet-ondersteunde modellen"
    - GL-RMQ1 (Comet Q)

## Voorbereiding {#preparation}

- Zorg voor een computer of laptop met een ethernetpoort. Als uw computer geen ethernetpoort heeft, hebt u een USB-naar-ethernetadapter nodig.
- Een voedingsadapter (voor de KVM)
- Een pinnetje (voor het Reset-gaatje)

## Stappen voor herstel {#unbrick-steps}

Volg de onderstaande stappen nauwkeurig om te voorkomen dat het herstel mislukt.

1. Download de firmware via het [downloadcentrum voor KVM-firmware](https://dl.gl-inet.com/kvm){target="_blank"} naar uw computer.

2. Koppel de voeding van de KVM los. Sluit uw computer aan op de ethernetpoort van de KVM.

3. Houd de resetknop stevig ingedrukt en **schakel tegelijkertijd uw KVM in**. **Laat de knop los bij het signaal dat hieronder bij uw model staat.** Heeft uw KVM een aanraakscherm, wacht dan op de melding op het scherm.

    !!! note "Knipperpatronen van de led per model"

        - **Comet (GL-RM1)**: terwijl u de resetknop ingedrukt houdt, knippert de blauwe led 5 keer. Laat de resetknop na de 5 keer knipperen los; de blauwe led blijft dan continu branden.

        - **Comet PoE (GL-RM1PE)**: terwijl u de resetknop ingedrukt houdt, knippert de blauwe led 5 keer. Laat de resetknop na de 5 keer knipperen los; de blauwe led blijft dan continu branden.

        - **Comet Pro (GL-RM10)**: Houd de resetknop tijdens het inschakelen ongeveer 5 seconden ingedrukt. Laat de knop pas los wanneer het scherm dat aangeeft. De KVM gaat naar de U-Boot-modus.

        - **Comet 5G (GL-RM10RC)**: Houd de resetknop tijdens het inschakelen ongeveer 5 seconden ingedrukt. Laat de knop pas los wanneer het scherm dat aangeeft. De KVM gaat naar de U-Boot-modus.

        - **Comet X (GL-RM4PE)**: Houd de resetknop tijdens het inschakelen ongeveer 5 seconden ingedrukt. Laat de knop pas los wanneer het scherm dat aangeeft. De KVM gaat naar de U-Boot-modus.

4. Stel het IP-adres van uw computer handmatig in op **192.168.1.2**. Hieronder vindt u stapsgewijze instructies voor de verschillende besturingssystemen.

    ??? "Windows 7 / Windows 10"

        1. Ga naar **Control Panel** -> **Network and Internet** -> **Network and Sharing Center** -> **Change adapter settings**.

        2. Klik met de rechtermuisknop op **Local Area Connection** -> **Properties**.

        3. Klik op **Internet Protocol Version 4 (TCP/IPv4)** -> **Properties**.

        4. Stel het **IP address** handmatig in op `192.168.1.2`.

        5. Stel het **Subnet mask** in op `255.255.255.0`. Stel **Default gateway** in op `192.168.1.1`.

            ![IPv4-eigenschappen](https://static.gl-inet.com/docs/kvm/faq/debrick/win7_set_ip.jpg){class="glboxshadow"}

        6. U kunt de voorkeurs-DNS-server leeg laten. Vul zo nodig `192.168.1.1` of `8.8.8.8` in.

        7. Klik op de knop **OK**.

    ??? "Windows 11"

        1. Open Instellingen.

        2. Klik op **Network & Internet**.

        3. Klik op het tabblad **Ethernet**.

            ![Ethernet in Windows 11](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet.png){class="glboxshadow"}

        4. Klik onder "IP assignment" op de knop **Edit**.

            ![Ethernet bewerken in Windows 11](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit1.png){class="glboxshadow"}

        5. Selecteer de optie **Manual**.

            ![Ethernet bewerken in Windows 11](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit2.png){class="glboxshadow"}

        6. Zet de schakelaar **IPv4** aan.

        7. Stel het statische **IP address** in op **192.168.1.2**.

            ![Ethernet bewerken in Windows 11](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit3.png){class="glboxshadow"}

        8. Stel het **Subnet mask** in op **255.255.255.0**. Stel **Gateway** in op `192.168.1.1`.

        9. U kunt de voorkeurs-DNS-server leeg laten. Vul zo nodig `192.168.1.1` of `8.8.8.8` in.

        10. Klik op de knop **Save**.

    ??? "macOS"

        **Opmerking:** De stappen gebruiken macOS Big Sur 11 als voorbeeld. Kies voor een andere versie uw macOS-versie bij [Apple Support](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"}.

        1. Klik linksboven in het scherm op het **Apple**-pictogram en selecteer **System Preferences**.

            ![Systeemvoorkeuren in macOS](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences.png){class="glboxshadow"}

        2. Klik op **Network**.

            ![Netwerk in de systeemvoorkeuren van macOS](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences_network.png){class="glboxshadow"}

        3. Klik links op **Ethernet**, klik vervolgens op de vervolgkeuzelijst naast **Configure IPv4** en selecteer **Manually**. Als u een USB-ethernetadapter gebruikt, wordt Ethernet mogelijk niet gevonden en wordt in plaats daarvan de naam van de USB-ethernetadapter weergegeven.

            ![Handmatig IP-adres in macOS](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_1.png){class="glboxshadow"}

        4. Stel **IPv4 Address** in op `192.168.1.2`, **Subnet Mask** op `255.255.255.0` en **Router** op `192.168.1.1` en klik rechtsonder op de knop Apply.

            ![Handmatig IP-adres in macOS](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        De onderstaande stappen gebruiken Ubuntu 24.04 LTS Desktop als voorbeeld.

        1. Open **Settings** -> **Network** en klik op het tandwiel naast **Wired**.

            ![linux ip manually 1](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_1.png){class="glboxshadow"}

        2. Selecteer **IPv4** en stel **IPv4 Method** in op **Manual**. Stel bij **Addresses** het veld **Address** in op `192.168.1.2` en **Netmask** op `255.255.255.0`.

            ![linux ip manually 2](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_2.png){class="glboxshadow"}

        3. Klik op **Apply** en schakel de bekabelde verbinding uit en weer in om de wijzigingen toe te passen.

5. Ga in de browser naar **http://192.168.1.1**. Dit is de webinterface van U-Boot.

    ![Webinterface van U-Boot](https://static.gl-inet.com/docs/kvm/faq/debrick/uboot_ui.png){class="glboxshadow" width="700"}

    !!! Note

        - Kunt u de webinterface van U-Boot niet openen, controleer dan of er een VPN of proxy actief is op uw computer en schakel die zo nodig uit.

        - De webinterface kan verschillen per productiedatum en U-Boot-versie. Om veiligheidsredenen bieden we momenteel geen afzonderlijke U-Boot-upgrades aan.

6. Klik op **Choose file** en selecteer het firmwarebestand. Klik vervolgens op de knop **Update firmware**.

7. Wacht ongeveer 3 minuten. **Schakel uw KVM NIET uit tijdens de update.** De KVM start automatisch opnieuw op zodra de firmware is geflasht.

8. Zet de IP-instellingen van de computer die u in stap 4 hebt gewijzigd weer terug.

9. Koppel de ethernetkabel tussen uw computer en de KVM los en verbind uw KVM via deze ethernetkabel of via wifi met een netwerkbron (bijvoorbeeld een router of netwerkswitch).

    Wacht ongeveer 1 minuut zodat de KVM internettoegang kan krijgen. Daarna kunt u uw KVM weer openen.

    **Opmerking:** De configuratie-instellingen blijven doorgaans behouden. Ze worden echter teruggezet naar de standaardwaarden als een configuratiefout de systeemstoring veroorzaakte waarvoor herstel nodig was.

---

Hebt u nog vragen? Bezoek ons [communityforum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.

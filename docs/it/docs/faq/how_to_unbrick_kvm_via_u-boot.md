# Come ripristinare il KVM tramite U-Boot {#how-to-unbrick-kvm-via-u-boot}

Se il KVM non si avvia più correttamente dopo modifiche fai da te o l'installazione di un firmware errato, puoi reinstallare il firmware usando la modalità di ripristino di U-Boot.

**Nota:** GL-RMQ1 (Comet Q) non supporta l'installazione del firmware tramite U-Boot. Ripristinalo tramite USB OTG. Consulta [Come ripristinare il KVM tramite USB OTG](../tutorials/how_to_unbrick_kvm_via_usb_otg.md).

## Modelli supportati {#supported-models}

!!! note "Modelli supportati"
    - GL-RM1 (Comet)
    - GL-RM1PE (Comet PoE)
    - GL-RM10 (Comet Pro)
    - GL-RM10RC (Comet 5G)
    - GL-RM4PE (Comet X)

!!! note "Modelli non supportati"
    - GL-RMQ1 (Comet Q)

## Preparazione {#preparation}

- Prepara un computer fisso o portatile con una porta Ethernet. Se il computer non dispone di una porta Ethernet, è necessario un adattatore USB-Ethernet.
- Un alimentatore (per il KVM)
- Uno spillo (da inserire nel foro Reset)

## Procedura di ripristino {#unbrick-steps}

Per evitare che il ripristino non riesca, segui scrupolosamente i passaggi indicati di seguito.

1. Scarica il firmware sul computer dal [centro download del firmware KVM](https://dl.gl-inet.com/kvm){target="_blank"}.

2. Scollega l'alimentazione del KVM. Collega il computer alla porta Ethernet del KVM.

3. Tieni premuto il pulsante Reset e **accendi il KVM contemporaneamente**. **Rilascia il pulsante al segnale indicato sotto per il tuo modello.** Se il KVM ha un touchscreen, aspetta l'indicazione sullo schermo.

    !!! note "Sequenze di lampeggio del LED per modello"

        - **Comet (GL-RM1)**: mentre tieni premuto il pulsante Reset, il LED blu lampeggia 5 volte. Rilascia il pulsante dopo i 5 lampeggi; il LED blu rimarrà acceso fisso.

        - **Comet PoE (GL-RM1PE)**: mentre tieni premuto il pulsante Reset, il LED blu lampeggia 5 volte. Rilascia il pulsante dopo i 5 lampeggi; il LED blu rimarrà acceso fisso.

        - **Comet Pro (GL-RM10)**: Tieni premuto Reset per circa 5 secondi mentre accendi il KVM. Rilascia il pulsante solo quando lo schermo lo indica. Il KVM entra in modalità U-Boot.

        - **Comet 5G (GL-RM10RC)**: Tieni premuto Reset per circa 5 secondi mentre accendi il KVM. Rilascia il pulsante solo quando lo schermo lo indica. Il KVM entra in modalità U-Boot.

        - **Comet X (GL-RM4PE)**: Tieni premuto Reset per circa 5 secondi mentre accendi il KVM. Rilascia il pulsante solo quando lo schermo lo indica. Il KVM entra in modalità U-Boot.

4. Imposta manualmente l'indirizzo IP del computer su **192.168.1.2**. Consulta le istruzioni per il tuo sistema operativo riportate di seguito.

    ??? "Windows 7 / Windows 10"

        1. Vai su **Control Panel** -> **Network and Internet** -> **Network and Sharing Center** -> **Change adapter settings**.

        2. Fai clic con il pulsante destro del mouse su **Local Area Connection** -> **Properties**.

        3. Fai clic su **Internet Protocol Version 4 (TCP/IPv4)** -> **Properties**.

        4. Imposta manualmente **IP address** su `192.168.1.2`.

        5. Imposta **Subnet mask** su `255.255.255.0`. Imposta **Default gateway** su `192.168.1.1`.

            ![ipv4 properties](https://static.gl-inet.com/docs/kvm/faq/debrick/win7_set_ip.jpg){class="glboxshadow"}

        6. Puoi lasciare vuoto il server DNS preferito. Se è richiesto, inserisci `192.168.1.1` o `8.8.8.8`.

        7. Fai clic sul pulsante **OK**.

    ??? "Windows 11"

        1. Apri Settings.

        2. Fai clic su **Network & Internet**.

        3. Fai clic sulla scheda **Ethernet**.

            ![windows 11 ethernet](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet.png){class="glboxshadow"}

        4. Nella sezione "IP assignment", fai clic sul pulsante **Edit**.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit1.png){class="glboxshadow"}

        5. Seleziona l'opzione **Manual**.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit2.png){class="glboxshadow"}

        6. Attiva l'interruttore **IPv4 toggle**.

        7. Imposta **IP address** statico su **192.168.1.2**.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit3.png){class="glboxshadow"}

        8. Imposta **Subnet mask** su **255.255.255.0**. Imposta **Gateway** su `192.168.1.1`.

        9. Puoi lasciare vuoto il server DNS preferito. Se è richiesto, inserisci `192.168.1.1` o `8.8.8.8`.

        10. Fai clic sul pulsante **Save**.

    ??? "macOS"

        **Nota:** I passaggi mostrano macOS Big Sur 11. Per un'altra versione, seleziona la tua versione di macOS sul [supporto Apple](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"}.

        1. Fai clic sull'icona **Apple** nell'angolo in alto a sinistra dello schermo e seleziona **System Preferences**.

            ![macos system preferences](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences.png){class="glboxshadow"}

        2. Fai clic su **Network**.

            ![macos system preferences network](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences_network.png){class="glboxshadow"}

        3. Fai clic su **Ethernet** a sinistra, quindi sul menu a discesa accanto a **Configure IPv4** e seleziona **Manually**. Se usi un adattatore USB-Ethernet, la connessione potrebbe essere indicata con il nome dell'adattatore anziché con Ethernet.

            ![macos ip manually](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_1.png){class="glboxshadow"}

        4. Imposta **IPv4 Address** su `192.168.1.2`, **Subnet Mask** su `255.255.255.0` e **Router** su `192.168.1.1`, quindi fai clic sul pulsante Apply nell'angolo in basso a destra.

            ![macos ip manually](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        I passaggi seguenti usano Ubuntu 24.04 LTS Desktop come esempio.

        1. Apri **Settings** -> **Network** e fai clic sull'ingranaggio accanto a **Wired**.

            ![linux ip manually 1](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_1.png){class="glboxshadow"}

        2. Seleziona **IPv4** e imposta **IPv4 Method** su **Manual**. In **Addresses**, imposta **Address** su `192.168.1.2` e **Netmask** su `255.255.255.0`.

            ![linux ip manually 2](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_2.png){class="glboxshadow"}

        3. Fai clic su **Apply**, quindi disattiva e riattiva la connessione cablata per applicare le modifiche.

5. Apri **http://192.168.1.1** nel browser per accedere all'interfaccia web di U-Boot.

    ![Uboot web ui](https://static.gl-inet.com/docs/kvm/faq/debrick/uboot_ui.png){class="glboxshadow" width="700"}

    !!! Note

        - Se non riesci ad accedere all'interfaccia web di U-Boot, disattiva eventuali VPN o proxy attivi sul computer.

        - L'interfaccia web può variare in base alla data di produzione e alla versione di U-Boot. Per motivi di sicurezza, al momento non sono disponibili aggiornamenti separati per U-Boot.

6. Fai clic su **Choose file** e seleziona il file del firmware. Poi fai clic sul pulsante **Update firmware**.

7. Attendi circa 3 minuti. **NON spegnere il KVM durante l'aggiornamento.** Il KVM si riavvia automaticamente al termine dell'installazione del firmware.

8. Ripristina le impostazioni IP del computer modificate al passaggio 4.

9. Scollega il cavo Ethernet tra il computer e il KVM, quindi collega il KVM a una rete, ad esempio a un router o a uno switch di rete, usando lo stesso cavo Ethernet oppure il Wi-Fi.

    Attendi circa 1 minuto affinché il KVM ottenga l'accesso a Internet. Potrai quindi accedere nuovamente al KVM.

    **Nota:** in genere le impostazioni di configurazione vengono mantenute. Tuttavia, se il guasto che ha richiesto il ripristino è stato causato da un errore di configurazione, verranno ripristinate le impostazioni predefinite.

---

Hai altre domande? Visita il nostro [forum della community](https://forum.gl-inet.com){target="_blank"} oppure [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.

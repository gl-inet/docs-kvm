# Come accedere al KVM da remoto tramite Tailscale {#how-to-access-kvm-remotely-via-tailscale}

Il KVM GL.iNet integra Tailscale e può essere associato alla sua rete virtuale per l'accesso remoto, senza installare l'app GLKVM né usare il servizio cloud. Questa soluzione è particolarmente utile quando il dispositivo di controllo non esegue Windows, macOS, Android o iOS e quindi non può installare l'app GLKVM, oppure quando non vuoi usare l'app o il servizio cloud.

Segui questi passaggi per accedere da remoto al KVM GL.iNet tramite Tailscale.

## Associare il KVM a Tailscale {#bind-kvm-to-tailscale}

**Prima di iniziare, collega il KVM e il dispositivo di controllo alla stessa rete locale.**

1. Apri un browser sul dispositivo di controllo. Per una migliore compatibilità, è consigliato Chrome o Edge.

2. Accedi localmente alla console del KVM tramite nome di dominio o indirizzo IP. In questo esempio useremo il dominio predefinito.

    Digita `glkvm.local` nella barra degli indirizzi. Verrai indirizzato alla pagina di accesso di GLKVM. Inserisci la password di amministratore.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

3. Dopo l'accesso, vai su **Apps Center** -> **Tailscale**. Attiva Tailscale e fai clic su **Bind Device**.

    ![enable tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enable_tailscale.png){class="glboxshadow"}

4. Verrai indirizzato alla pagina di accesso di Tailscale. Inserisci il tuo indirizzo e-mail per accedere.

    ![log in tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

5. Dopo l'accesso, la pagina indica che stai per collegare il dispositivo glkvm alla tua tailnet. Fai clic su **Connect**.

    ![connect kvm to tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_kvm_to_tailscale.png){class="glboxshadow"}

    Il dispositivo KVM verrà associato alla tua tailnet.

    ![bind kvm successful](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_kvm_successful.png){class="glboxshadow"}

6. Verrai reindirizzato alla console di Tailscale, dove il dispositivo **glkvm** comparirà nella sezione **Machines**.

    ![tailscale console 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_1.png){class="glboxshadow"}

## Associare il dispositivo di controllo {#bind-the-controlling-device}

L'esempio seguente mostra come associare alla rete Tailscale un portatile Windows usato come dispositivo di controllo.

1. Installa Tailscale sul portatile da [qui](https://tailscale.com/download){target="_blank"}.

2. Avvia Tailscale sul portatile e accedi con lo stesso indirizzo e-mail.

    ![log in tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

3. Dopo l'accesso, la pagina indica che stai per collegare il portatile, cioè il dispositivo di controllo, alla tua tailnet. Fai clic su **Connect**.

    ![connect pc to tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_pc_to_tailscale.png){class="glboxshadow"}

    Il portatile verrà associato alla tua tailnet.

    ![bind pc successful](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_pc_successful.png){class="glboxshadow"}

4. Verrai reindirizzato alla console di Tailscale, dove anche il dispositivo di controllo comparirà nella sezione **Machines**.

    ![tailscale console 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_2.png){class="glboxshadow"}

## Accesso remoto tramite Tailscale {#remote-access-via-tailscale}

Nella console di Tailscale, fai clic su **Address** di glkvm, `100.104.185.26` in questo esempio.

![get vittual ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/get_vitual_ip.png){class="glboxshadow"}

Vedrai quattro valori:

- glkvm, nome del dispositivo
- glkvm.tail1fd0.ts.net, dominio assegnato da Tailscale
- fd7a:115c:a1e0:301:b92f, IPv6 virtuale
- 100.104.185.26, IPv4 virtuale.

Questi valori vengono assegnati da Tailscale per identificare il dispositivo e consentire la comunicazione sulla rete virtuale. Puoi accedere al dispositivo KVM da remoto usando il dominio assegnato da Tailscale, l'IPv4 virtuale o l'IPv6 virtuale.

Prendiamo come esempio l'IPv4 virtuale.

1. Copia l'indirizzo IPv4 virtuale del dispositivo KVM.

2. Apri una nuova scheda e incolla l'indirizzo IP nella barra degli indirizzi.

    ![access vitual ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enter_vitual_ip.png){class="glboxshadow"}

    Potrebbe comparire un errore di privacy. [Perché viene visualizzato questo errore?](privacy_error_from_your_browser.md){target="_blank"}

    ![privacy error](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/privacy_error.png){class="glboxshadow"}

    Fai clic su **Advanced**, quindi su **Proceed to 100.104.185.26**. Verrai reindirizzato alla pagina di accesso di GLKVM.

    ![proceed](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/proceed.png){class="glboxshadow"}

3. Inserisci la password di amministratore per accedere. Ora puoi accedere al KVM GL.iNet e al dispositivo controllato tramite l'IP virtuale Tailscale.

    ![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/remote_access_via_tailscale.png){class="glboxshadow"}

## Configurare il KVM come nodo di uscita {#set-up-kvm-as-an-exit-node}

Quando accedi al KVM da remoto tramite Tailscale, puoi anche configurarlo come **nodo di uscita** per instradare il traffico Internet del dispositivo di controllo attraverso la rete del KVM. Questa configurazione non è necessaria se vuoi soltanto accedere da remoto alla console del KVM tramite Tailscale.

Segui i passaggi qui sotto per configurare **glkvm** come nodo di uscita Tailscale. In questo esempio usiamo un portatile come dispositivo di controllo.

Prima di iniziare, assicurati che il KVM e il portatile siano connessi alla stessa rete Tailscale e che il KVM sia connesso a Internet.

1. Accedi alla console del KVM e vai su **Apps Center** -> **Tailscale**. Seleziona la casella **Run** accanto a **Exit Node**.

    ![Nodo di uscita 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-1.png){class="glboxshadow"}

2. Apri la [console di amministrazione Tailscale](https://login.tailscale.com/admin/machines) e individua il KVM nell'elenco dei dispositivi. Sotto il suo nome dovrebbe comparire l'etichetta **Exit Node**.

    ![Nodo di uscita 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-2.png){class="glboxshadow"}

    Fai clic sull'icona con i tre puntini a destra e seleziona **Edit exit node**.

    ![Nodo di uscita 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-3.png){class="glboxshadow"}

    Seleziona **Allow exit node routing for glkvm**, quindi fai clic su **Save**.

    ![Nodo di uscita 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-4.png){class="glboxshadow"}

    Una volta applicate le modifiche, l'etichetta **Exit Node** sotto il nome del dispositivo **glkvm** diventerà blu.

    ![Nodo di uscita 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-5.png){class="glboxshadow"}

3. Seleziona glkvm come nodo di uscita per il portatile.

    Avvia Tailscale sul portatile. L'icona di Tailscale comparirà nell'area di notifica in basso a destra.

    Fai clic con il pulsante destro del mouse sull'icona, fai clic su **Exit nodes** e seleziona glkvm.

    ![Nodo di uscita 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-6.png){class="glboxshadow" width=500}

    Ora tutto il traffico Internet del portatile passerà attraverso glkvm.

4. Verifica la connettività.

    1. Sul portatile, apri un browser e visita [ipcheck.ing](https://ipcheck.ing/) o un altro sito di verifica dell'indirizzo IP. La pagina mostrerà l'indirizzo IP pubblico del nodo di uscita Tailscale, confermando che il portatile accede a Internet tramite il nodo di uscita (glkvm, situato a Hong Kong in questo esempio).

        ![Verifica della connettività 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-1.png){class="glboxshadow" width=600}

    2. Premi `Win+R`, digita `cmd` e premi Invio per aprire il prompt dei comandi. Quindi esegui `tracert google.com` per tracciare il percorso verso Google. In questo esempio, il primo hop è glkvm, a indicare che il traffico di prova passa attraverso il nodo di uscita KVM.

        ![Verifica della connettività 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-2.png){class="glboxshadow"}

    3. Disconnetti il nodo di uscita per effettuare una prova comparativa.

        Fai clic con il pulsante destro del mouse sull'icona di Tailscale nell'area di notifica in basso a destra, fai clic su **Exit nodes** e seleziona **None** per smettere di usare il nodo di uscita.

        ![Verifica della connettività 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-3.png){class="glboxshadow" width=500}

        Apri una nuova scheda del browser e visita [ipcheck.ing](https://ipcheck.ing/) o un altro servizio di verifica dell'indirizzo IP. La pagina mostrerà ora il tuo indirizzo IP pubblico locale, confermando che il portatile accede a Internet tramite la connessione locale (a Bogotá in questo esempio).

        ![Verifica della connettività 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-4.png){class="glboxshadow" width=600}

Per ulteriori informazioni, consulta [Nodi di uscita (instradamento di tutto il traffico)](https://tailscale.com/docs/features/exit-nodes).

??? note "Cosa devo fare se non riesco ad accedere a Internet dopo aver selezionato il KVM come nodo di uscita?"

    Se i siti web non si caricano dopo aver selezionato il KVM come nodo di uscita, potrebbe esserci un problema di risoluzione DNS.

    Apri l'app Tailscale sul portatile, vai su **Settings** e disattiva **Tailscale DNS**.

    ![Impostazioni Tailscale 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale-settings.png){class="glboxshadow"}

    Prova di nuovo ad aprire un sito web. La disattivazione di **Tailscale DNS** non disattiva il nodo di uscita.

## Configurare le route di sottorete {#set-up-subnet-routes}

Quando accedi al KVM da remoto tramite Tailscale, puoi anche abilitare le **route di sottorete** per accedere ad altri dispositivi sulla rete locale del KVM, anche se non hanno Tailscale installato. Questa configurazione non è necessaria se vuoi soltanto accedere da remoto alla console del KVM tramite Tailscale.

In questo esempio, il KVM è collegato a un router Flint 3 (GL-BE9300) sulla sottorete `192.168.8.0/24` e usiamo un portatile come dispositivo di controllo.

Prima di iniziare, assicurati che il KVM e il portatile siano connessi alla stessa rete Tailscale.

1. Accedi alla console del KVM e vai su **Apps Center** -> **Tailscale**. Seleziona la casella **Run** accanto a **Subnet Routes**.

    ![Sottorete 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-1.png){class="glboxshadow"}

    Verifica che la sottorete visualizzata corrisponda alla rete locale a cui vuoi accedere (`192.168.8.0/24` in questo esempio).

2. Apri la [console di amministrazione Tailscale](https://login.tailscale.com/admin/machines) e individua il KVM nell'elenco dei dispositivi.

    ![Sottorete 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-2.png){class="glboxshadow"}

    Fai clic sull'icona con i tre puntini a destra e seleziona **Edit subnet routes**.

    ![Sottorete 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-3.png){class="glboxshadow"}

    Seleziona la sottorete a cui vuoi accedere, quindi fai clic su **Save** per approvarla.

    ![Sottorete 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-4.png){class="glboxshadow"}

    Una volta applicate le modifiche, l'etichetta **Subnets** sotto il nome del dispositivo **glkvm** diventerà blu.

    ![Sottorete 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-5.png){class="glboxshadow"}

3. Sul portatile, apri un browser e visita `http://192.168.8.1`. Se si carica il pannello di amministrazione web del Flint 3, hai effettuato l'accesso al router tramite la route di sottorete del KVM.

    Per accedere ad altri dispositivi sulla sottorete annunciata, usa i loro indirizzi IP locali e le porte dei servizi appropriate. I dispositivi di destinazione devono consentire l'accesso a tali servizi.

    ![Sottorete 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-6.png){class="glboxshadow"}

---

Hai altre domande? Visita il nostro [forum della community](https://forum.gl-inet.com){target="_blank"} oppure [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.

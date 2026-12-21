# De KVM op afstand openen via Tailscale {#how-to-access-kvm-remotely-via-tailscale}

De GL.iNet KVM is geïntegreerd met Tailscale, zodat u de KVM voor externe toegang aan het virtuele Tailscale-netwerk kunt koppelen – zonder de GLKVM-app te installeren of de cloudservice te gebruiken. Dit is vooral handig als uw besturende apparaat geen Windows, macOS, Android of iOS gebruikt (en de GLKVM-app er dus niet op kan worden geïnstalleerd), of als u de GLKVM-app of de cloudservice niet wilt gebruiken.

Volg deze stappen om uw GL.iNet KVM op afstand te openen via Tailscale.

## De KVM aan Tailscale koppelen {#bind-kvm-to-tailscale}

**Verbind uw KVM en het besturende apparaat voordat u begint met hetzelfde lokale netwerk.**

1. Open een browser op het besturende apparaat. Voor een betere compatibiliteit wordt Chrome of Edge aanbevolen.
    
2. Meld u lokaal aan bij de console van uw KVM via de domeinnaam of het IP-adres. Hier gebruiken we de standaarddomeinnaam als voorbeeld.

    Voer `glkvm.local` in de adresbalk in. U wordt naar de aanmeldpagina van GLKVM geleid. Voer uw beheerderswachtwoord in.

    ![Lokale toegang via domeinnaam](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

3. Ga na het aanmelden naar **Apps Center** -> **Tailscale**. Schakel Tailscale in en klik op **Bind Device**.

    ![Tailscale inschakelen](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enable_tailscale.png){class="glboxshadow"}

4. U wordt naar de aanmeldpagina van Tailscale geleid. Voer uw e-mailadres in om u aan te melden.

    ![Aanmelden bij Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

5. Na het aanmelden meldt de pagina dat u op het punt staat het apparaat glkvm met uw tailnet te verbinden. Klik op **Connect**.

    ![KVM met het tailnet verbinden](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_kvm_to_tailscale.png){class="glboxshadow"}

    Uw KVM-apparaat wordt dan aan uw tailnet gekoppeld.

    ![KVM gekoppeld](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_kvm_successful.png){class="glboxshadow"}
    
6. U wordt doorgestuurd naar uw Tailscale-console, waar onder **Machines** een apparaat met de naam **glkvm** wordt weergegeven.

    ![Tailscale-console 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_1.png){class="glboxshadow"}

## Het besturende apparaat koppelen {#bind-the-controlling-device}

In het onderstaande voorbeeld ziet u hoe u een Windows-laptop (als besturend apparaat) aan het Tailscale-netwerk koppelt.

1. Installeer Tailscale op uw laptop via [deze pagina](https://tailscale.com/download){target="_blank"}.

2. Start Tailscale op de laptop en meld u aan met hetzelfde e-mailadres.

    ![Aanmelden bij Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

3. Na het aanmelden meldt de pagina dat u op het punt staat de laptop (het besturende apparaat) met uw tailnet te verbinden. Klik op **Connect**.

    ![Pc met het tailnet verbinden](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_pc_to_tailscale.png){class="glboxshadow"}

    Uw laptop wordt dan aan uw tailnet gekoppeld.

    ![Pc gekoppeld](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_pc_successful.png){class="glboxshadow"}

4. U wordt doorgestuurd naar uw Tailscale-console, waar het besturende apparaat nu ook onder **Machines** wordt weergegeven.

    ![Tailscale-console 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_2.png){class="glboxshadow"}

## Externe toegang via Tailscale {#remote-access-via-tailscale}

Klik in de Tailscale-console op het **Address** van glkvm (in dit voorbeeld `100.104.185.26`).

![Virtueel IP-adres opvragen](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/get_vitual_ip.png){class="glboxshadow"}

U ziet vier waarden:

- glkvm (apparaatnaam)
- glkvm.tail1fd0.ts.net (door Tailscale toegewezen domeinnaam)
- fd7a:115c:a1e0:301:b92f (virtueel IPv6-adres)
- 100.104.185.26 (virtueel IPv4-adres).

Deze waarden worden door Tailscale toegewezen voor apparaatidentificatie en communicatie binnen het virtuele netwerk. U kunt uw KVM-apparaat op afstand openen via de door Tailscale toegewezen domeinnaam, het virtuele IPv4-adres of het virtuele IPv6-adres.

We nemen het virtuele IPv4-adres als voorbeeld.

1. Kopieer het virtuele IPv4-adres van uw KVM-apparaat.

2. Open een nieuw tabblad en plak het IP-adres in de adresbalk.

    ![Virtueel IP-adres openen](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enter_vitual_ip.png){class="glboxshadow"}

    Mogelijk verschijnt er een privacyfout. [Waarom krijg ik deze privacyfout?](privacy_error_from_your_browser.md){target="_blank"}

    ![Privacyfout](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/privacy_error.png){class="glboxshadow"}

    Klik op **Advanced** en vervolgens op **Proceed to 100.104.185.26**. U wordt doorgestuurd naar de aanmeldpagina van GLKVM.

    ![Doorgaan](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/proceed.png){class="glboxshadow"}

3. Voer uw beheerderswachtwoord in om u aan te melden. U kunt uw GL.iNet KVM en het bestuurde apparaat nu openen via het virtuele IP-adres van Tailscale.

    ![Externe toegang gelukt](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/remote_access_via_tailscale.png){class="glboxshadow"}

## De KVM als exitnode instellen {#set-up-kvm-as-an-exit-node}

Wanneer u uw KVM op afstand opent via Tailscale, kunt u de KVM ook als **Exit Node** configureren om het internetverkeer van uw besturende apparaat via het netwerk van de KVM te leiden. Deze configuratie is niet nodig als u alleen de KVM-console op afstand wilt openen via Tailscale.

Volg de onderstaande stappen om **glkvm** als Tailscale-exitnode in te stellen. In dit voorbeeld gebruiken we een laptop als besturend apparaat.

Zorg er voordat u begint voor dat uw KVM en laptop met hetzelfde Tailscale-netwerk zijn verbonden en dat de KVM met internet is verbonden.

1. Meld u aan bij uw KVM-console en ga naar **Apps Center** -> **Tailscale**. Schakel het selectievakje **Run** naast **Exit Node** in.

    ![Exitnode 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-1.png){class="glboxshadow"}

2. Open de [Tailscale-beheerconsole](https://login.tailscale.com/admin/machines) en zoek uw KVM-apparaat in de apparatenlijst. Onder de naam hoort het label **Exit Node** te verschijnen.

    ![Exitnode 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-2.png){class="glboxshadow"}

    Klik op het pictogram met de drie puntjes aan de rechterkant en selecteer **Edit exit node**.

    ![Exitnode 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-3.png){class="glboxshadow"}

    Selecteer **Allow exit node routing for glkvm** en klik vervolgens op **Save**.

    ![Exitnode 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-4.png){class="glboxshadow"}

    Zodra de wijzigingen zijn toegepast, wordt het label **Exit Node** onder de apparaatnaam **glkvm** blauw.

    ![Exitnode 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-5.png){class="glboxshadow"}

3. Selecteer glkvm als exitnode voor uw laptop.

    Start Tailscale op uw laptop. Het Tailscale-pictogram verschijnt in het systeemvak rechtsonder.

    Klik met de rechtermuisknop op het pictogram, klik op **Exit nodes** en selecteer glkvm.

    ![Exitnode 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-6.png){class="glboxshadow" width=500}

    Al het internetverkeer van uw laptop loopt nu via glkvm.

4. Test de verbinding.

    1. Open een webbrowser op uw laptop en bezoek [ipcheck.ing](https://ipcheck.ing/) of een andere website om uw IP-adres op te zoeken. De pagina toont het openbare IP-adres van uw Tailscale-exitnode. Dit bevestigt dat de laptop via de exitnode toegang tot internet heeft (in dit voorbeeld glkvm in Hongkong).

        ![Verbinding testen 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-1.png){class="glboxshadow" width=600}

    2. Druk op `Win+R`, typ `cmd` en druk op Enter om de opdrachtprompt te openen. Voer vervolgens `tracert google.com` uit om de route naar Google te traceren. In dit voorbeeld is glkvm de eerste hop, wat aangeeft dat het testverkeer via de KVM-exitnode loopt.

        ![Verbinding testen 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-2.png){class="glboxshadow"}

    3. Verbreek de verbinding met de exitnode voor een vergelijkingstest.

        Klik met de rechtermuisknop op het Tailscale-pictogram in het systeemvak rechtsonder, klik op **Exit nodes** en selecteer **None** om de exitnode niet meer te gebruiken.

        ![Verbinding testen 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-3.png){class="glboxshadow" width=500}

        Open een nieuw browsertabblad en bezoek [ipcheck.ing](https://ipcheck.ing/) of een andere dienst om uw IP-adres op te zoeken. De pagina toont nu uw lokale openbare IP-adres. Dit bevestigt dat uw laptop nu via uw lokale verbinding toegang tot internet heeft (in dit voorbeeld Bogotá).

        ![Verbinding testen 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-4.png){class="glboxshadow" width=600}

Raadpleeg voor meer informatie [Exitnodes (al het verkeer routeren)](https://tailscale.com/docs/features/exit-nodes).

??? note "Wat moet ik doen als ik geen toegang tot internet heb nadat ik de KVM als exitnode heb geselecteerd?"

    Als websites niet laden nadat u uw KVM als exitnode hebt geselecteerd, is er mogelijk een probleem met de DNS-resolutie.

    Open de Tailscale-app op de laptop, ga naar **Settings** en schakel **Tailscale DNS** uit.

    ![Tailscale-instellingen 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale-settings.png){class="glboxshadow"}

    Probeer opnieuw een website te openen. Als u **Tailscale DNS** uitschakelt, wordt de exitnode niet uitgeschakeld.

## Subnetroutes instellen {#set-up-subnet-routes}

Wanneer u uw KVM op afstand opent via Tailscale, kunt u ook **Subnet Routes** inschakelen om toegang te krijgen tot andere apparaten op het lokale netwerk van de KVM, zelfs als Tailscale daar niet op is geïnstalleerd. Deze configuratie is niet nodig als u alleen de KVM-console op afstand wilt openen via Tailscale.

In dit voorbeeld is de KVM verbonden met een Flint 3 (GL-BE9300)-router op het subnet `192.168.8.0/24` en gebruiken we een laptop als besturend apparaat.

Zorg er voordat u begint voor dat uw KVM en laptop met hetzelfde Tailscale-netwerk zijn verbonden.

1. Meld u aan bij uw KVM-console en ga naar **Apps Center** -> **Tailscale**. Schakel het selectievakje **Run** naast **Subnet Routes** in.

    ![Subnet 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-1.png){class="glboxshadow"}

    Controleer of het weergegeven subnet overeenkomt met het lokale netwerk waartoe u toegang wilt krijgen (in dit voorbeeld `192.168.8.0/24`).

2. Open de [Tailscale-beheerconsole](https://login.tailscale.com/admin/machines) en zoek uw KVM in de apparatenlijst.

    ![Subnet 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-2.png){class="glboxshadow"}

    Klik op het pictogram met de drie puntjes aan de rechterkant en selecteer **Edit subnet routes**.

    ![Subnet 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-3.png){class="glboxshadow"}

    Selecteer het subnet waartoe u toegang wilt krijgen en klik vervolgens op **Save** om het goed te keuren.

    ![Subnet 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-4.png){class="glboxshadow"}

    Zodra de wijzigingen zijn toegepast, wordt het label **Subnets** onder de apparaatnaam **glkvm** blauw.

    ![Subnet 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-5.png){class="glboxshadow"}

3. Open een webbrowser op uw laptop en ga naar `http://192.168.8.1`. Als het webbeheerpaneel van de Flint 3 wordt geladen, hebt u de router via de subnetroute van de KVM bereikt.

    Gebruik de lokale IP-adressen en de juiste servicepoorten om toegang te krijgen tot andere apparaten op het geadverteerde subnet. De doelapparaten moeten toegang tot die services toestaan.

    ![Subnet 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-6.png){class="glboxshadow"}

---

Hebt u nog vragen? Bezoek ons [communityforum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.

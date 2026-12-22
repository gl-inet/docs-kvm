# Så kommer du åt KVM-enheten på distans via Tailscale {#how-to-access-kvm-remotely-via-tailscale}

GL.iNet KVM har integrerat stöd för Tailscale, så att du kan koppla enheten till det virtuella Tailscale-nätverket för fjärråtkomst – utan att installera GLKVM-appen eller använda molntjänsten. Det är särskilt användbart när den styrande enheten inte kör Windows, macOS, Android eller iOS (och därför inte kan installera GLKVM-appen), eller när du inte vill använda GLKVM-appen eller molntjänsten.

Följ stegen nedan för att komma åt din GL.iNet KVM på distans via Tailscale.

## Koppla KVM-enheten till Tailscale {#bind-kvm-to-tailscale}

**Anslut KVM-enheten och den styrande enheten till samma lokala nätverk innan du börjar.**

1. Öppna en webbläsare på den styrande enheten. Chrome eller Edge rekommenderas för bättre kompatibilitet.

2. Logga in på KVM-konsolen lokalt via domännamn eller IP-adress. Här används standarddomänen som exempel.

    Ange `glkvm.local` i adressfältet. Du kommer till inloggningssidan för GLKVM. Ange ditt administratörslösenord.

    ![Lokal åtkomst via domän](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

3. När du har loggat in går du till **Apps Center** -> **Tailscale**. Aktivera Tailscale och klicka på **Bind Device**.

    ![Aktivera Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enable_tailscale.png){class="glboxshadow"}

4. Du kommer till inloggningssidan för Tailscale. Ange din e-postadress för att logga in.

    ![Logga in på Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

5. När du har loggat in visar sidan att du är på väg att ansluta enheten glkvm till ditt tailnet. Klicka på **Connect**.

    ![Anslut KVM-enheten till tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_kvm_to_tailscale.png){class="glboxshadow"}

    KVM-enheten kopplas sedan till ditt tailnet.

    ![KVM-enheten har kopplats](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_kvm_successful.png){class="glboxshadow"}

6. Du omdirigeras till Tailscale-konsolen, där en enhet med namnet **glkvm** visas under **Machines**.

    ![Tailscale-konsolen 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_1.png){class="glboxshadow"}

## Koppla den styrande enheten {#bind-the-controlling-device}

Exemplet nedan visar hur du kopplar en bärbar Windows-dator (som styrande enhet) till Tailscale-nätverket.

1. Installera Tailscale på den bärbara datorn [här](https://tailscale.com/download){target="_blank"}.

2. Kör Tailscale på den bärbara datorn och logga in med samma e-postadress.

    ![Logga in på Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

3. När du har loggat in visar sidan att du är på väg att ansluta den bärbara datorn (dvs. den styrande enheten) till ditt tailnet. Klicka på **Connect**.

    ![Anslut datorn till tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_pc_to_tailscale.png){class="glboxshadow"}

    Den bärbara datorn kopplas sedan till ditt tailnet.

    ![Datorn har kopplats](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_pc_successful.png){class="glboxshadow"}

4. Du omdirigeras till Tailscale-konsolen, där även den styrande enheten visas under **Machines**.

    ![Tailscale-konsolen 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_2.png){class="glboxshadow"}

## Fjärråtkomst via Tailscale {#remote-access-via-tailscale}

Klicka på glkvm-enhetens **Address** (`100.104.185.26` i det här exemplet) i Tailscale-konsolen.

![Hämta virtuell IP-adress](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/get_vitual_ip.png){class="glboxshadow"}

Fyra värden visas:

- glkvm (enhetsnamn)
- glkvm.tail1fd0.ts.net (domän som tilldelats av Tailscale)
- fd7a:115c:a1e0:301:b92f (virtuell IPv6-adress)
- 100.104.185.26 (virtuell IPv4-adress).

De tilldelas av Tailscale för identifiering av enheten och kommunikation i det virtuella nätverket. Du kan komma åt KVM-enheten på distans med den domän som Tailscale har tilldelat, den virtuella IPv4-adressen eller den virtuella IPv6-adressen.

Vi tar den virtuella IPv4-adressen som exempel.

1. Kopiera KVM-enhetens virtuella IPv4-adress.

2. Öppna en ny flik och klistra in IP-adressen i adressfältet.

    ![Öppna den virtuella IP-adressen](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enter_vitual_ip.png){class="glboxshadow"}

    Ett sekretessfel kan visas. [Varför får jag det här sekretessfelet?](privacy_error_from_your_browser.md){target="_blank"}

    ![Sekretessfel](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/privacy_error.png){class="glboxshadow"}

    Klicka på **Advanced** och sedan på **Proceed to 100.104.185.26**. Du omdirigeras till inloggningssidan för GLKVM.

    ![Fortsätt](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/proceed.png){class="glboxshadow"}

3. Ange ditt administratörslösenord för att logga in. Nu kan du komma åt din GL.iNet KVM och den styrda enheten via den virtuella Tailscale-IP-adressen.

    ![Fjärråtkomst lyckades](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/remote_access_via_tailscale.png){class="glboxshadow"}

## Ställa in KVM-enheten som utgångsnod {#set-up-kvm-as-an-exit-node}

När du använder fjärråtkomst till KVM-enheten via Tailscale kan du även konfigurera KVM-enheten som en **Exit Node** för att dirigera den styrande enhetens internettrafik genom KVM-enhetens nätverk. Den här inställningen behövs inte om du bara vill komma åt KVM-konsolen på distans via Tailscale.

Följ stegen nedan för att ställa in **glkvm** som en Tailscale-utgångsnod. I det här exemplet använder vi en bärbar dator som styrande enhet.

Innan du börjar ska du kontrollera att KVM-enheten och den bärbara datorn är anslutna till samma Tailscale-nätverk och att KVM-enheten är ansluten till internet.

1. Logga in på KVM-konsolen och gå till **Apps Center** -> **Tailscale**. Markera kryssrutan **Run** bredvid **Exit Node**.

    ![Utgångsnod 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-1.png){class="glboxshadow"}

2. Öppna [Tailscales administratörskonsol](https://login.tailscale.com/admin/machines) och leta upp KVM-enheten i enhetslistan. Etiketten **Exit Node** ska visas under enhetens namn.

    ![Utgångsnod 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-2.png){class="glboxshadow"}

    Klicka på ikonen med tre punkter till höger och välj **Edit exit node**.

    ![Utgångsnod 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-3.png){class="glboxshadow"}

    Välj **Allow exit node routing for glkvm** och klicka sedan på **Save**.

    ![Utgångsnod 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-4.png){class="glboxshadow"}

    När ändringarna har tillämpats blir etiketten **Exit Node** under enhetsnamnet **glkvm** blå.

    ![Utgångsnod 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-5.png){class="glboxshadow"}

3. Välj glkvm som utgångsnod för den bärbara datorn.

    Starta Tailscale på den bärbara datorn. Tailscale-ikonen visas i meddelandefältet längst ned till höger.

    Högerklicka på ikonen, klicka på **Exit nodes** och välj glkvm.

    ![Utgångsnod 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-6.png){class="glboxshadow" width=500}

    Nu går all internettrafik från den bärbara datorn genom glkvm.

4. Testa anslutningen.

    1. Öppna en webbläsare på den bärbara datorn och besök [ipcheck.ing](https://ipcheck.ing/) eller någon annan webbplats för IP-adressökning. Sidan visar den offentliga IP-adress som tillhör din Tailscale-utgångsnod. Det bekräftar att den bärbara datorn ansluter till internet via utgångsnoden (glkvm i Hongkong i det här exemplet).

        ![Testa anslutningen 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-1.png){class="glboxshadow" width=600}

    2. Tryck på `Win+R`, skriv `cmd` och tryck på Enter för att öppna kommandotolken. Kör sedan `tracert google.com` för att spåra vägen till Google. I det här exemplet är glkvm det första hoppet, vilket visar att testtrafiken passerar genom KVM-utgångsnoden.

        ![Testa anslutningen 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-2.png){class="glboxshadow"}

    3. Koppla från utgångsnoden för att göra ett jämförande test.

        Högerklicka på Tailscale-ikonen i meddelandefältet längst ned till höger, klicka på **Exit nodes** och välj **None** för att sluta använda utgångsnoden.

        ![Testa anslutningen 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-3.png){class="glboxshadow" width=500}

        Öppna en ny flik i webbläsaren och besök [ipcheck.ing](https://ipcheck.ing/) eller någon annan tjänst för IP-adressökning. Sidan visar nu din lokala offentliga IP-adress. Det bekräftar att den bärbara datorn i stället ansluter till internet via din lokala anslutning (Bogotá i det här exemplet).

        ![Testa anslutningen 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-4.png){class="glboxshadow" width=600}

Mer information finns i [Utgångsnoder (dirigera all trafik)](https://tailscale.com/docs/features/exit-nodes).

??? note "Vad ska jag göra om jag inte kan komma åt internet efter att ha valt KVM-enheten som utgångsnod?"

    Om webbplatser inte laddas efter att du har valt KVM-enheten som utgångsnod kan det bero på ett problem med DNS-uppslagning.

    Öppna Tailscale-appen på den bärbara datorn, gå till **Settings** och inaktivera **Tailscale DNS**.

    ![Tailscale-inställningar 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale-settings.png){class="glboxshadow"}

    Försök öppna en webbplats igen. Att inaktivera **Tailscale DNS** inaktiverar inte utgångsnoden.

## Ställa in undernätsrutter {#set-up-subnet-routes}

När du använder fjärråtkomst till KVM-enheten via Tailscale kan du även aktivera **Subnet Routes** för att komma åt andra enheter i KVM-enhetens lokala nätverk, även om de inte har Tailscale installerat. Den här inställningen behövs inte om du bara vill komma åt KVM-konsolen på distans via Tailscale.

I det här exemplet är KVM-enheten ansluten till en Flint 3-router (GL-BE9300) i undernätet `192.168.8.0/24`, och vi använder en bärbar dator som styrande enhet.

Innan du börjar ska du kontrollera att KVM-enheten och den bärbara datorn är anslutna till samma Tailscale-nätverk.

1. Logga in på KVM-konsolen och gå till **Apps Center** -> **Tailscale**. Markera kryssrutan **Run** bredvid **Subnet Routes**.

    ![Undernät 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-1.png){class="glboxshadow"}

    Kontrollera att det undernät som visas motsvarar det lokala nätverk du vill komma åt (`192.168.8.0/24` i det här exemplet).

2. Öppna [Tailscales administratörskonsol](https://login.tailscale.com/admin/machines) och leta upp KVM-enheten i enhetslistan.

    ![Undernät 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-2.png){class="glboxshadow"}

    Klicka på ikonen med tre punkter till höger och välj **Edit subnet routes**.

    ![Undernät 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-3.png){class="glboxshadow"}

    Välj det undernät du vill komma åt och klicka sedan på **Save** för att godkänna det.

    ![Undernät 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-4.png){class="glboxshadow"}

    När ändringarna har tillämpats blir etiketten **Subnets** under enhetsnamnet **glkvm** blå.

    ![Undernät 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-5.png){class="glboxshadow"}

3. Öppna en webbläsare på den bärbara datorn och gå till `http://192.168.8.1`. Om Flint 3:s webbaserade administrationspanel laddas har du kommit åt routern via KVM-enhetens undernätsrutt.

    Använd de lokala IP-adresserna och lämpliga tjänsteportar för att komma åt andra enheter i det annonserade undernätet. Målenheterna måste tillåta åtkomst till dessa tjänster.

    ![Undernät 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-6.png){class="glboxshadow"}

---

Har du fortfarande frågor? Besök vårt [communityforum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.

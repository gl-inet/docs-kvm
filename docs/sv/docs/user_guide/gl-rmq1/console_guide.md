# Konsolguide för Comet Q (GL-RMQ1) {#comet-q-gl-rmq1-console-guide}

**Obs!** Om du får problem när du använder Comet Q kan du läsa [vanliga frågor om Comet Q](faqs.md) för information om funktionsbegränsningar och felsökning.

---

## Session {#session}

Gå till **Session** i konsolen. Inställningssidan består av fyra avsnitt:

- [Video](#video)
- [Ljud](#audio)
- [Tangentbord](#keyboard)
- [Mus](#mouse)

### Video {#video}

Du kan anpassa videoinställningar i konsolen, till exempel EDID, videokvalitet, videoöverföring och skärmorientering.

![video](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-video.png){class="glboxshadow"}

- **Type**: välj typ av styrd enhet.

    Systemet tillämpar automatiskt rekommenderat musläge och rekommenderade EDID-inställningar för att ge bästa bildförhållande och styrprecision. Ändra det här alternativet om enheten inte identifieras korrekt eller om du behöver använda en anpassad typ.

- **EDID**: förkortning för Extended Display Identification Data. Den matchar automatiskt de optimala visningsparametrarna.

    Standardinställningen passar de flesta scenarier och behöver i regel inte ändras. Mer information finns [här](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}. Om skärmen inte uppdateras efter att du har justerat EDID startar du om den styrda enheten.

- **Transfer**: växla videoöverföringsmetod mellan WebRTC och Direct. WebRTC ger smidig video och stabilt ljud. Direct ger låg latens och förlustfri video men stöder inte ljudöverföring.

- **Quality**: justera videokvaliteten till Low/Medium/High/Ultra-high/Lossless beroende på din nätverksmiljö och dina krav på upplösning.

- **Orientation**: justera konsolens rotationsvinkel till 0°/90°/180°/270°.

- **View**: inställningen avgör hur bilden skalas när du ändrar storlek på webbläsarfönstret. Tillgängliga alternativ: Adaptive, Best Picture Quality, Original Pixel.

### Ljud {#audio}

Du kan justera ljudinställningarna för den styrda enheten.

![audio](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-audio.png){class="glboxshadow"}

- **Speaker**: styr ljudutgången från den styrda enheten (t.ex. systemljud, ljud från video).

- **Microphone**: överför lokalt ljud (t.ex. din röst) från den styrande enheten till fjärrsidan. Den har stöd för avstängning av ljudet med ett klick och ett kortkommando som aktiverar mikrofonen medan det hålls intryckt (dvs. Press To Speak).

    **Obs!** Kortkommandot måste konfigureras manuellt under [Inställningar](#usb-devices) innan det kan användas.

### Tangentbord {#keyboard}

Under Keyboard kan du konfigurera inställningarna för tangentbordsanvändning på den styrda enheten.

![keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-keyboard.png){class="glboxshadow"}

- **Bad Link Mode**: det vill säga att tangenterna släpps omedelbart. Varje tangenttryckning skickas som ett enda snabbt tryck och släpp, vilket förhindrar fastnade tangenter eller oavsiktlig upprepad inmatning vid fjärrstyrning.

- **Show Virtual Keyboard**: visa och använd det virtuella tangentbordet i konsolen.

    ![show virtual keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-show-virtual-keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS**: funktionen byter plats på Cmd- och Ctrl-tangenterna för att säkerställa tangentbordskompatibilitet mellan olika operativsystem.

### Mus {#mouse}

Du kan justera musinställningarna för en bättre upplevelse på den styrda enheten.

![mouse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-mouse.png){class="glboxshadow"}

- **Show Local Cursor**: visa den aktuella enhetens muspekare på skärmen.

- **Mouse Jiggle**: funktionen Mouse Jiggle simulerar små, periodiska musrörelser för att förhindra att den styrda enheten går i viloläge efter långvarig inaktivitet, till exempel under fjärrmöten och serverhantering.

- **Scroll Rate**: hastigheten med vilken mushjulet rullar, eller antalet rader/enheter som rullas per hjulvarv, vilket påverkar hur snabbt innehållet rör sig på fjärrskärmen.

- **Scroll Direction**: avgör om innehållet på fjärrskärmen rör sig i samma riktning (naturlig rullning) eller motsatt riktning (traditionell rullning) när du rullar mushjulet uppåt/nedåt.

    Fyra riktningslägen finns: Standard, Vertical Invert, Horizontal Invert och Both Invert.

- **Mouse Mode**: gör det möjligt att växla mellan absolut läge (Absolute) och relativt läge (Relative) för smidig och exakt markörstyrning i olika fjärrstyrningsscenarier.

    !!! note "Vad är skillnaden mellan absolut och relativt musläge?"

        - **Relative Mode**: muspositionen beräknas utifrån rörelser i stället för fasta skärmkoordinater. Du måste klicka i fjärrfönstret för att styra musen. Markören är låst inom fjärrskärmen och kan inte flyttas ut smidigt. Läget ger bättre kompatibilitet med BIOS, äldre system och inbyggda enheter.

        - **Absolute Mode**: muspositionen motsvarar exakta skärmkoordinater. Fjärrmarkören följer den lokala markören smidigt och exakt, så att du sömlöst kan röra dig mellan din lokala skärm och fjärrskärmen. Läget är idealiskt för daglig skrivbordsstyrning och precisionsarbete, även om en viss fördröjning kan uppstå på grund av nätverksöverföringen.

        Kort sagt: använd absolut läge för smidig daglig styrning och relativt läge för BIOS-åtkomst, vissa äldre enheter som inte stöder absolut positionering eller för att undvika oavsiktliga markörrörelser.

- **Relative Sensitivity**: tillgängligt när Mouse Mode är Relative.

- **Primary Button**: välj vänster eller höger knapp som primär musknapp. Den här funktionen infördes för Comet Q i firmware v1.10.1.

## Verktygslåda {#toolbox}

Gå till **Toolbox** i konsolen. Sidan Toolbox består av fem avsnitt:

- [Urklipp](#clipboard)
- [OCR](#ocr)
- [Kortkommandon](#shortcut)
- [Wake on LAN](#wake-on-lan)
- [Terminal](#terminal)

### Urklipp {#clipboard}

Med urklippet kan du enkelt klistra in text från den styrande enheten till den styrda enheten, utan att behöva överföra filer.

![Urklipp i verktygslådan](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-clipboard.png){class="glboxshadow"}

### OCR {#ocr}

Med OCR (optisk teckenigenkänning) kan du välja ett område på fjärrskärmen och enkelt extrahera text från det. Den här funktionen infördes för Comet Q i firmware v1.10.1.

Klicka på nedåtpilen för att välja önskat igenkänningsspråk, till exempel kinesiska, engelska eller tvåspråkigt (Zh/En).

![recognition language](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-ocr.png){class="glboxshadow"}

Klicka sedan på **Capture**, så tonas fjärrskärmen ned. Rita en ruta runt texten som du vill extrahera, så identifierar systemet den automatiskt. Därefter kan du kopiera den igenkända texten efter behov.

![copy text](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/ocr-copy-text.png){class="glboxshadow"}

Med den här funktionen kan du enkelt fånga text från fjärrskärmen (dvs. den styrda enheten) och kopiera den till den lokala styrande enheten.

### Kortkommandon {#shortcut}

Med kortkommandon kan du utföra åtgärder snabbare utan att använda det virtuella tangentbordet, så att du arbetar effektivare och sparar tid i det dagliga arbetet. Här finns några vanliga kortkommandon.

![Kortkommandon i verktygslådan 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut1.png){class="glboxshadow"}

Klicka på **Modify** för att ändra kortkommandona efter behov.

![Kortkommandon i verktygslådan 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut2.png){class="glboxshadow"}

### Wake-on-LAN {#wake-on-lan}

Wake-on-LAN (WOL) är en teknik som gör det möjligt att starta den styrda enheten på distans eller väcka den från ett energisparläge.

Klicka på **Add Device** och välj en enhet i samma LAN.

![toolbox-wol](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-wake-on-lan.png){class="glboxshadow"}

![wol-add-device](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-device.png){class="glboxshadow" width=500}

Om enheten som du vill lägga till inte finns i listan klickar du på **Add Manually** och anger enhetens namn och MAC-adress.

![wol-add-manually](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-manually.png){class="glboxshadow" width=500}

### Terminal {#terminal}

Du kan öppna Comet Q:s terminal för att göra avancerade inställningar. Klicka på **Access**.

![Terminal i verktygslådan 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal1.png){class="glboxshadow"}

Du omdirigeras till GLKVM-terminalen.

![Terminal i verktygslådan 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal2.png){class="glboxshadow"}

## Virtuella medier {#virtual-media}

Gå till **Virtual Media** i konsolen. Comet Q kan emulera en USB-enhet med läs- och skrivåtkomst, så att du kan dela och hantera filer mellan den styrande och den styrda enheten.

![Virtuella medier](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/virtual-media.png){class="glboxshadow"}

### Fildelning {#file-sharing}

**Följ stegen nedan för att dela filer från den styrande enheten till den styrda enheten.**

1. Dra filer till rutan eller klicka på den för att ladda upp filer från den styrande enheten, eller ladda upp från en URL.

    När filerna har laddats upp visas de enligt nedan.

    ![Fildelning 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing1.png){class="glboxshadow"}

2. Klicka på **Mount To Remote** -> **File Sharing**.

    ![Fildelning 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing2.png){class="glboxshadow"}

3. Ett fönster med stegen för fildelning visas i konsolen, enligt bilden nedan.

    ![Fildelning 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing3.png){class="glboxshadow"}

4. Vänta ett ögonblick, så kan en enhet med namnet **"GLKVM"** visas automatiskt på skärmen. Du ser då att filerna som du tidigare laddade upp från den styrande enheten till Comet Q har delats med den styrda enheten. Nu kan du visa, flytta eller ta bort filerna på den här enheten från den styrda enheten.

    ![Fildelning 4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing4.png){class="glboxshadow"}

    **Tips!** Om enheten inte visas automatiskt öppnar du **This PC** på den styrda enheten.

    ![Den här datorn](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/thispc.png){class="glboxshadow"}

    Leta sedan upp enheten med namnet **GLKVM**. Nu kan du visa, flytta eller ta bort filerna på den här enheten.

5. Om du vill sluta dela klickar du på **Virtual Media** i verktygsfältet och klickar på **Stop Sharing**.

    ![Sluta dela 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing1.png){class="glboxshadow"}

**Följ stegen nedan för att dela filer från den styrda enheten till den styrande enheten.**

1. Flytta eller kopiera filerna som du vill dela till enheten **GLKVM** på den styrda enheten.

    I det här exemplet har en PDF-fil med namnet "gl-rm10_datasheet" flyttats från den styrda enhetens skrivbord till enheten **GLKVM**.

    ![Fildelning 5](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing5.png){class="glboxshadow"}

2. Gå till Comet Q:s konsol, klicka på **Virtual Media** i verktygsfältet och klicka på **Stop Sharing**.

    ![Sluta dela 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing2.png){class="glboxshadow"}

3. Filen visas sedan under **Virtual Media**, enligt bilden nedan. Nu kan du ladda ned filen från Comet Q till den styrande enheten.

    ![Fildelning 6](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing6.png){class="glboxshadow"}

### Formatera disken {#format-disk}

Du kan formatera disken eller inaktivera de virtuella medierna med ett klick.

![Formatera disken](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/format-disable.png){class="glboxshadow"}

- **Format**: raderar alla data på disken och initierar om dess filsystemstruktur.

- **Disable**: om du inaktiverar de virtuella medierna startas KVM-enheten om omedelbart.

## Appcenter {#apps-center}

Gå till **Apps Center** i konsolen. Här finns de integrerade programmen.

![Appcenter](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"} är en WireGuard-baserad mesh-VPN-tjänst som bygger krypterade privata peer-to-peer-nätverk mellan enheter utan portvidarebefordran eller komplicerad brandväggskonfiguration.

Comet Q är integrerad med Tailscale, så att du kan komma åt den på distans via det virtuella Tailscale-nätverket.

Koppla bara Comet Q och den styrande enheten till samma Tailscale-konto. Därefter kan du komma åt din Comet Q på distans genom att ange dess **Tailscale virtual IP** i en webbläsare på den styrande enheten, utan att installera GLKVM-appen. Mer information finns [här](../../faq/remote_access_via_tailscale.md){target="_blank"}.

Efter kopplingen visar konsolen det länkade Tailscale-kontot och låser upp avancerade funktioner som Exit Node och Subnet Routes.

![tailscale enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-tailscale-enabled.png){class="glboxshadow" width=430}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"} skapar krypterade virtuella overlay-nätverk som förbinder utspridda enheter över hela världen som om de fanns i samma lokala nätverk.

Comet Q är integrerad med ZeroTier, så att du kan komma åt den på distans via det virtuella ZeroTier-nätverket.

Anslut bara Comet Q och den styrande enheten till samma ZeroTier-nätverk. Därefter kan du komma åt din Comet Q på distans genom att ange dess **ZeroTier IP** i en webbläsare på den styrande enheten, utan att installera GLKVM-appen. Mer information finns [här](../../faq/remote_access_via_zerotier.md){target="_blank"}.

Efter anslutningen visar konsolen ZeroTier-nätverkets ID och den virtuella IP-adressen.

![zerotier enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-zerotier-enabled.png){class="glboxshadow" width=430}

### NetBird {#netbird}

[NetBird](https://netbird.io/){target="_blank"} är en nätverksplattform med öppen källkod baserad på nolltillit (zero trust) som låter dig bygga säkra privata nätverk för hem- och företagsbruk. Som ett WireGuard®-baserat overlay-nätverk ger NetBird säker åtkomst till dina enheter när som helst och var som helst.

Comet Q har integrerat stöd för NetBird, så att du kan komma åt enheten på distans via det virtuella NetBird-nätverket. Den här funktionen infördes för Comet Q i firmware v1.10.1.

Koppla bara Comet Q och den styrande enheten till samma NetBird-konto. Därefter kan du komma åt din Comet Q på distans genom att ange dess **NetBird virtual IP** i en webbläsare på den styrande enheten, utan att installera GLKVM-appen. Mer information finns [här](../../faq/remote_access_via_netbird.md){target="_blank"}.

Efter kopplingen visar konsolen den virtuella NetBird-IP-adressen.

![netbird enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-netbird-enabled.png){class="glboxshadow" width=430}

## Hjälp {#help}

Gå till **Help** i konsolen. Här hittar du mer information om GL.iNet KVM och hjälpdokumentation, och du kan exportera loggar för felsökning.

![Hjälp](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/help.png){class="glboxshadow"}

## Verktygsfält {#toolbar}

I konsolens övre högra hörn finns följande verktyg:

- [Dölj verktygsfältet](#collapse)
- [Helskärm](#fullscreen)
- [Uppgradering](#upgrade)
- [Anslutningsstatistik](#connection-stats)
- [Molntjänst](#cloud-service)
- [Logga ut](#logout)

### Dölj {#collapse}

Klicka på uppåtpilen i det övre högra hörnet för att dölja verktygsfältet.

![Dölj 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse1.png){class="glboxshadow"}

När verktygsfältet är dolt klickar du på nedåtpilen högst upp för att visa det igen.

![Dölj 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse2.png){class="glboxshadow"}

### Helskärm {#fullscreen}

Klicka på helskärmsikonen (fyrkantig) i det övre högra hörnet för att växla till helskärmsläge.

![Helskärm 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen1.png){class="glboxshadow"}

Lämna helskärmsläget genom att hålla ned **Esc**-tangenten eller klicka på ikonen för att avsluta helskärm (rutnätsformad) i det övre högra hörnet.

![Helskärm 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen2.png){class="glboxshadow"}

### Uppgradering {#upgrade}

Klicka på firmwareversionen i det övre högra hörnet för att söka efter uppdateringar.

![Firmwareuppgradering 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade1.png){class="glboxshadow"}

I popup-fönstret kan du göra en onlineuppgradering om det finns nyare firmware. Du kan också ladda ned den senaste firmwaren från [Firmware Download Center](https://dl.gl-inet.com/kvm){target="_blank"} och göra en lokal uppgradering vid behov.

![firmware upgrade 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade2.png){class="glboxshadow" width=434}

### Anslutningsstatistik {#connection-stats}

Connection Stats innehåller en datapanel som övervakar latens, jitter och andra mätvärden i realtid.

Klicka på listikonen för att visa enhetens status och realtidsdata.

![data dashboard 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_1.png){class="glboxshadow"}

Klicka på diagramikonen för att visa statistik, bland annat nätverkslatens, nätverksjitter, paketförlust, bildfrekvens i realtid och uppspelningsfördröjning.

![data dashboard 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_2.png){class="glboxshadow"}

### Molntjänst {#cloud-service}

Med GL.iNet KVM Cloud kan du komma åt den styrda enheten på distans. Mer information finns [här](../../faq/remote_access_via_cloud.md){target="_blank"}.

När din Comet Q har kopplats till molnet visar konsolen molnstatusen enligt nedan.

![Molntjänst](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/cloud.png){class="glboxshadow"}

### Logga ut {#logout}

Klicka på utloggningsikonen för att logga ut.

![layout](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/logout.png){class="glboxshadow"}

## Inställningar {#settings}

Klicka på inställningsikonen i navigeringsfältet i konsolen för att öppna inställningssidan nedan. Funktionen introducerades i firmware v1.10.1.

- [USB-enheter](#usb-devices)
- [Preferenser](#preferences)
- [Nätverk](#network)
- [Säkerhet](#security)
- [Moln](#cloud)
- [System](#system)

![Settings](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings.png){class="glboxshadow"}

### USB-enheter {#usb-devices}

USB Devices ger central hantering av alla emulerade USB-enheter. På den här sidan kan du slå på eller av virtuell kringutrustning för bättre kompatibilitet med den styrda värden.

![USB Emulated Devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-usb-devices.png){class="glboxshadow"}

- **Microphone**

    När mikrofonen är avstängd kan du klicka på Settings för att anpassa kortkommandon efter dina vanor. Håll ned det tilldelade kortkommandot för att börja tala. När du släpper det stängs mikrofonen av igen.

    ![mic settings 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-1.png){class="glboxshadow" width=600}

    ![mic settings 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-2.png){class="glboxshadow" width=434}

- **Device Identity**

    Anpassa eller ändra den KVM-identitet som den styrda enheten identifierar. Observera att EDID och enhetsidentiteten hålls synkroniserade. Om du ändrar den ena uppdateras den andra automatiskt, så att enheten identifieras korrekt.

    ![device Identity](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/device-identity.png){class="glboxshadow" width=350}

### Preferenser {#preferences}

Under Preferences hanterar du layoutinställningar, systeminställningar och inställningar för enhetens skärm.

![Preferences](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings_preferences.png){class="glboxshadow"}

- **Layout Preferences**: du kan välja om verktygsfältet ska visas i helskärmsläge och om statusfältet ska visas i fönsterläge.

- **System Settings**: välj webbläsarens flikrubrik (Tab Title), språk (Language: kinesiska, engelska eller japanska), färgläge (Color Mode: Light eller Dark) och tidszon för din region (Timezone).

- **Device Screen**: du kan hantera och förhandsgranska enhetens skärm. Tillgängliga inställningar är Time Format och Wallpaper.

### Nätverk {#network}

Du kan kontrollera och ändra Comet Q:s nätverksinformation, till exempel värdnamn och IP-adress.

![network](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-network.png){class="glboxshadow"}

- **Hostname**: du kan ändra enhetens värdnamn direkt i konsolen.

- **Wireless**: när Comet Q är ansluten till ett Wi-Fi-nätverk visas dess IP-adress, gateway och MAC-adress här.

    Om du vill ansluta till ett annat Wi-Fi-nätverk klickar du på **Switch Network** och väljer ett nätverk i listan över tillgängliga nätverk, eller klickar på **Join other network** för att ange nätverksuppgifterna manuellt.

    ![join wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-1.png){class="glboxshadow" width=500}

    Du kan också använda **Preset Wi-Fi** för att spara ett nätverk i förväg. Ange dess SSID, välj säkerhetstyp, ange lösenordet om det behövs och klicka på **Save**.

    **Obs!** Endast ett nätverk kan förinställas. När enheten upptäcker det förinställda Wi-Fi-nätverket ansluter den till det först.

    ![preset wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-2.png){class="glboxshadow" width=500}

### Säkerhet {#security}

Under Security kan du ändra administratörslösenordet, aktivera tvåfaktorsautentisering och anpassa TLS-certifikatet.

![security](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-security.png){class="glboxshadow"}

- Ändra administratörslösenordet

    ![change admin password](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/change-password.png){class="glboxshadow" width="434"}

- 2FA: aktivera tvåfaktorsautentisering för att skydda ditt konto.

    ![2FA](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/2fa.png){class="glboxshadow" width="434"}

- TLS-certifikat

    Systemet använder det förinstallerade standardcertifikatet för åtkomst via webbläsare. Om du vill använda ett eget TLS-certifikat för webbläsaråtkomst klickar du på **Custom** under TLS Certificate och laddar sedan upp din **certifikatfil och privata nyckelfil**.

    ![TLS certificate custom](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/tls-certificate.png){class="glboxshadow" width=650}

### Moln {#cloud}

Under Cloud kan du komma åt och hantera enheten på distans via molntjänster.

Du kan koppla enheten till molnet direkt via en URL. **More Settings** har alternativen Bind With Code och Download App samt Disable om det behövs.

![Cloud 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-1.png){class="glboxshadow"}

När kopplingen är klar kan du se informationen om det kopplade molnkontot. Klicka på **Access Cloud** för att hantera enheter eller på **More Settings** för att inaktivera eller koppla från vid behov.

![Cloud 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-2.png){class="glboxshadow"}

Du kan också utföra ovanstående hanteringsåtgärder via Cloud Service i det övre verktygsfältet.

### System {#system}

I systeminställningarna kan du konfigurera följande:

![system](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-system.png){class="glboxshadow"}

- **System**: klicka på **Reboot** för att starta om enheten, eller på **Reset** för att rensa enhetens aktuella konfiguration och konfigurera enheten på nytt.

- **Upgrade**: du kan aktivera Beta Center för att få betaversioner av firmware, eller använda Local Upgrade för att installera manuellt från en lokal fil.

    ![local Upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setthing_system_local_upgrade.png){class="glboxshadow" width=434}

- **Help & Support**: Export Log Files låter dig spara enhetens körloggar för felsökning och eftermarknadssupport. Help Document ger åtkomst till användarhandböcker, vanliga frågor och felsökningsdokumentation.

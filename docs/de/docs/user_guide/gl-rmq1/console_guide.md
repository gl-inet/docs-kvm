# Comet Q (GL-RMQ1) Konsolenhandbuch {#comet-q-gl-rmq1-console-guide}

**Hinweis:** Falls bei der Verwendung von Comet Q Probleme auftreten, finden Sie in den [häufig gestellten Fragen zu Comet Q](faqs.md) Informationen zu Funktionseinschränkungen und zur Fehlerbehebung.

---

## Sitzung {#session}

Navigieren Sie in der Konsole zu **Session**. Die Einstellungsseite umfasst vier Bereiche:

- [Video](#video)
- [Audio](#audio)
- [Tastatur](#keyboard)
- [Maus](#mouse)

### Video {#video}

Sie können die Videoeinstellungen in der Konsole anpassen, z. B. EDID, Videoqualität, Videoübertragung und Bildschirmausrichtung.

![video](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-video.png){class="glboxshadow"}

- **Type**: Wählen Sie den Typ Ihres gesteuerten Geräts aus.

    Das System wendet automatisch den empfohlenen Mausmodus und die empfohlenen EDID-Einstellungen an, um das beste Anzeige-Seitenverhältnis und eine hohe Steuerungsgenauigkeit bereitzustellen. Wechseln Sie diese Option, wenn das Gerät nicht korrekt erkannt wird oder Sie einen benutzerdefinierten Typ verwenden müssen.

- **EDID**: Kurz für Extended Display Identification Data. Diese Funktion wählt automatisch die optimalen Anzeigeparameter aus.

    Die Standardeinstellung ist für die meisten Szenarien geeignet und muss in der Regel nicht geändert werden. Details finden Sie [hier](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}. Wenn der Bildschirm nach der EDID-Anpassung nicht aktualisiert wird, starten Sie das gesteuerte Gerät neu.

- **Transfer**: Wechseln Sie die Videoübertragungsmethode zwischen WebRTC und Direct. WebRTC bietet flüssiges Video und stabiles Audio. Direct bietet geringe Latenz und verlustfreies Video, unterstützt jedoch keine Audioübertragung.

- **Quality**: Passen Sie die Videoqualität entsprechend Ihrer Netzwerkumgebung und den Anforderungen an die Auflösung auf Low/Medium/High/Ultra-high/Lossless an.

- **Orientation**: Stellen Sie den Drehwinkel der Konsole auf 0°/90°/180°/270° ein.

- **View**: Diese Einstellung bestimmt die Bildschirmskalierung beim Ändern der Größe des Browserfensters. Verfügbare Optionen: Adaptive, Best Picture Quality, Original Pixel.

### Audio {#audio}

Sie können die Audioeinstellungen für das gesteuerte Gerät anpassen.

![audio](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-audio.png){class="glboxshadow"}

- **Speaker**: Steuert die Audioausgabe des gesteuerten Geräts (z. B. Systemtöne, Videoaudio).

- **Microphone**: Überträgt lokales Audio (z. B. Ihre Stimme) vom steuernden Gerät an die Gegenstelle. Es unterstützt eine Ein-Klick-Stummschaltung sowie eine Shortcut-Funktion durch langes Drücken zum Aktivieren des Mikrofons (d. h. Press To Speak).

    **Hinweis**: Der Shortcut muss vor der Verwendung manuell unter [Settings](#usb-devices) konfiguriert werden.

### Tastatur {#keyboard}

Unter Keyboard können Sie die Einstellungen für die Tastaturbedienung des gesteuerten Geräts konfigurieren.

![keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-keyboard.png){class="glboxshadow"}

- **Bad Link Mode**: Bedeutet, dass Tasten sofort losgelassen werden. Jeder Tastendruck wird als einzelne schnelle Drücken-und-Loslassen-Aktion gesendet, wodurch während der Fernsteuerung hängende Tasten oder unbeabsichtigte wiederholte Eingaben verhindert werden.

- **Show Virtual Keyboard**: Zeigen Sie die virtuelle Tastatur in der Konsole an und verwenden Sie sie.

    ![show virtual keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-show-virtual-keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS**: Diese Funktion vertauscht die Tasten Cmd und Ctrl, um die Tastaturkompatibilität zwischen verschiedenen Betriebssystemen sicherzustellen.

### Maus {#mouse}

Sie können die Mauseinstellungen anpassen, um das gesteuerte Gerät komfortabler zu bedienen.

![mouse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-mouse.png){class="glboxshadow"}

- **Show Local Cursor**: Zeigt den Mauszeiger des aktuellen Geräts auf dem Bildschirm an.

- **Mouse Jiggle**: Die Funktion Mouse Jiggle simuliert dezente, periodische Mausbewegungen, um zu verhindern, dass das gesteuerte Gerät aufgrund längerer Inaktivität in den Ruhezustand wechselt, beispielsweise während Remote-Meetings oder bei der Serververwaltung.

- **Scroll Rate**: Bezeichnet die Geschwindigkeit, mit der das Mausrad scrollt, bzw. die Anzahl der Zeilen/Einheiten pro Mausradbewegung. Dies beeinflusst, wie schnell sich Inhalte auf der Gegenstelle bewegen.

- **Scroll Direction**: Legt fest, ob das Scrollen des Mausrads nach oben/unten Inhalte auf dem Remote-Bildschirm in dieselbe Richtung (natürliches Scrollen) oder in die entgegengesetzte Richtung (traditionelles Scrollen) bewegt.

    Es stehen vier Richtungsmodi zur Verfügung: Standard, Vertical Invert, Horizontal Invert und Both Invert.

- **Mouse Mode**: Ermöglicht das Umschalten zwischen Absolute Mode und Relative Mode, um in verschiedenen Fernsteuerungsszenarien eine flüssige und präzise Cursorsteuerung sicherzustellen.

    !!! note "Worin unterscheiden sich Absolute Mode und Relative Mode?"

        - **Relative Mode**: Die Mausposition wird anhand der Bewegung und nicht anhand fester Bildschirmkoordinaten berechnet. Sie müssen in das Remote-Fenster klicken, um die Maus zu steuern. Der Cursor ist innerhalb des Remote-Bildschirms gesperrt und kann sich nicht reibungslos herausbewegen. Dieser Modus bietet eine bessere Kompatibilität mit BIOS, älteren Systemen und eingebetteten Geräten.

        - **Absolute Mode**: Die Mausposition entspricht exakten Bildschirmkoordinaten. Der Remote-Cursor folgt dem lokalen Cursor flüssig und präzise, sodass ein nahtloser Wechsel zwischen Ihrem lokalen Bildschirm und dem Remote-Bildschirm möglich ist. Dieser Modus eignet sich ideal für die tägliche Desktop-Steuerung und präzise Aktionen, auch wenn es durch die Netzwerkübertragung zu einer leichten Verzögerung kommen kann.

        Kurz gesagt: Verwenden Sie Absolute für eine flüssige tägliche Steuerung; verwenden Sie Relative für BIOS-Zugriff, für einige ältere Geräte, die keine absolute Positionierung unterstützen, oder um versehentliche Cursorbewegungen zu vermeiden.

- **Relative Sensitivity**: Ist verfügbar, wenn Mouse Mode auf Relative eingestellt ist.

- **Primary Button**: Wählen Sie die linke oder rechte Taste als primäre Maustaste aus. Diese Funktion wurde für Comet Q mit Firmware v1.10.1 eingeführt.

## Toolbox {#toolbox}

Navigieren Sie in der Konsole zu **Toolbox**. Die Toolbox-Seite umfasst fünf Bereiche:

- [Clipboard](#clipboard)
- [OCR](#ocr)
- [Shortcut](#shortcut)
- [Wake on Lan](#wake-on-lan)
- [Terminal](#terminal)

### Clipboard {#clipboard}

Die Zwischenablage ermöglicht es Ihnen, Text einfach vom steuernden Gerät auf das gesteuerte Gerät einzufügen, ohne Dateien übertragen zu müssen.

![toolbox-clipboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-clipboard.png){class="glboxshadow"}

### OCR {#ocr}

OCR (Optical Character Recognition, optische Zeichenerkennung) ermöglicht es Ihnen, einen Bereich auf dem Remote-Bildschirm auszuwählen und Text daraus zu extrahieren. Diese Funktion wurde für Comet Q mit Firmware v1.10.1 eingeführt.

Klicken Sie zur Verwendung auf den Abwärtspfeil und wählen Sie die gewünschte Erkennungssprache aus, beispielsweise Chinesisch, Englisch oder zweisprachig (Zh/En).

![recognition language](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-ocr.png){class="glboxshadow"}

Klicken Sie anschließend auf **Capture**. Der Remote-Bildschirm wird abgedunkelt. Ziehen Sie einen Rahmen um den Text, den Sie extrahieren möchten; das System erkennt ihn automatisch. Anschließend können Sie den erkannten Text nach Bedarf kopieren.

![copy text](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/ocr-copy-text.png){class="glboxshadow"}

Mit dieser Funktion können Sie Text einfach vom Remote-Bildschirm, also dem gesteuerten Gerät, erfassen und auf das lokale steuernde Gerät kopieren.

### Shortcut {#shortcut}

Mit Shortcuts können Sie Aktionen schneller ausführen, ohne die virtuelle Tastatur zu verwenden. So arbeiten Sie effizienter und sparen Zeit bei alltäglichen Aufgaben. Hier finden Sie einige häufig verwendete Shortcuts.

![toolbox-shortcut1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut1.png){class="glboxshadow"}

Klicken Sie auf **Modify**, um die Shortcut-Optionen nach Bedarf anzupassen.

![toolbox-shortcut2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut2.png){class="glboxshadow"}

### Wake-on-Lan {#wake-on-lan}

Wake-on-LAN (WOL) ist eine Technologie, mit der das gesteuerte Gerät aus der Ferne eingeschaltet oder aus einem Energiesparzustand geweckt werden kann.

Klicken Sie auf **Add Device** und wählen Sie ein Gerät aus demselben LAN aus.

![toolbox-wol](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-wake-on-lan.png){class="glboxshadow"}

![wol-add-device](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-device.png){class="glboxshadow" width=500}

Wenn das Gerät, das Sie hinzufügen möchten, nicht in der Liste enthalten ist, klicken Sie auf **Add Manually** und geben Sie Gerätenamen und MAC-Adresse ein.

![wol-add-manually](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-manually.png){class="glboxshadow" width=500}

### Terminal {#terminal}

Sie können auf das Terminal des Comet Q zugreifen, um erweiterte Einstellungen vorzunehmen. Klicken Sie auf **Access**.

![toolbox-terminal1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal1.png){class="glboxshadow"}

Sie werden zum GLKVM-Terminal weitergeleitet.

![toolbox-terminal2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal2.png){class="glboxshadow"}

## Virtual Media {#virtual-media}

Navigieren Sie in der Konsole zu **Virtual Media**. Comet Q kann ein les- und beschreibbares USB-Laufwerk emulieren, sodass Sie Dateien zwischen dem steuernden Gerät und dem gesteuerten Gerät freigeben und verwalten können.

![virtual media](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/virtual-media.png){class="glboxshadow"}

### File Sharing {#file-sharing}

**Um Dateien vom steuernden Gerät für das gesteuerte Gerät freizugeben, führen Sie die folgenden Schritte aus.**

1. Ziehen Sie Dateien in das Feld oder klicken Sie darauf, um Dateien von Ihrem steuernden Gerät hochzuladen oder per URL hochzuladen.

    Nach dem Hochladen werden die Dateien wie folgt angezeigt.

    ![file-sharing1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing1.png){class="glboxshadow"}

2. Klicken Sie auf **Mount To Remote** -> **File Sharing**.

    ![file-sharing2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing2.png){class="glboxshadow"}

3. In der Konsole wird ein Fenster eingeblendet, das die Schritte für die Dateifreigabe wie unten dargestellt anzeigt.

    ![file-sharing3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing3.png){class="glboxshadow"}

4. Warten Sie einen Moment. Ein Laufwerk mit dem Namen **"GLKVM"** wird möglicherweise automatisch auf dem Bildschirm angezeigt. Anschließend sehen Sie, dass die Dateien, die Sie zuvor vom steuernden Gerät auf Comet Q hochgeladen haben, für das gesteuerte Gerät freigegeben wurden. Jetzt können Sie die Dateien in diesem Laufwerk auf dem gesteuerten Gerät anzeigen, verschieben oder löschen.

    ![file-sharing4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing4.png){class="glboxshadow"}

    **Tipps**: Wenn das Laufwerk nicht automatisch angezeigt wird, öffnen Sie **This PC** auf Ihrem gesteuerten Gerät.

    ![this pc](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/thispc.png){class="glboxshadow"}

    Suchen Sie anschließend ein Laufwerk mit dem Namen **GLKVM**. Jetzt können Sie die Dateien in diesem Laufwerk anzeigen, verschieben oder löschen.

5. Wenn Sie die Freigabe beenden möchten, klicken Sie in der Symbolleiste auf **Virtual Media** und anschließend auf **Stop Sharing**.

    ![stop sharing1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing1.png){class="glboxshadow"}

**Um Dateien vom gesteuerten Gerät für das steuernde Gerät freizugeben, führen Sie die folgenden Schritte aus.**

1. Verschieben oder kopieren Sie auf dem gesteuerten Gerät die Dateien, die Sie freigeben möchten, in das Laufwerk **GLKVM**.

    Beispielsweise wurde eine PDF-Datei mit dem Namen "gl-rm10_datasheet" vom Desktop des gesteuerten Geräts auf das Laufwerk **GLKVM** verschoben.

    ![file-sharing5](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing5.png){class="glboxshadow"}

2. Wechseln Sie zur Konsole des Comet Q, klicken Sie in der Symbolleiste auf **Virtual Media** und anschließend auf **Stop Sharing**.

    ![stop sharing2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing2.png){class="glboxshadow"}

3. Diese Datei wird anschließend wie unten dargestellt unter **Virtual Media** angezeigt. Jetzt können Sie diese Datei von Comet Q auf Ihr steuerndes Gerät herunterladen.

    ![file sharing6](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing6.png){class="glboxshadow"}

### Format Disk {#format-disk}

Sie können den Datenträger formatieren oder virtuelle Medien mit einem Klick deaktivieren.

![format disk](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/format-disable.png){class="glboxshadow"}

- **Format**: Löscht alle Daten auf dem Datenträger und initialisiert dessen Dateisystemstruktur neu.

- **Disable**: Durch das Deaktivieren der virtuellen Medien wird das KVM-Gerät sofort neu gestartet.

## Apps Center {#apps-center}

Navigieren Sie in der Konsole zu **Apps Center**. Die integrierten Anwendungen finden Sie hier.

![apps center](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"} ist ein auf WireGuard basierender Mesh-VPN-Dienst, der verschlüsselte Peer-to-Peer-Privatnetzwerke zwischen Geräten erstellt, ohne Portweiterleitung oder komplexe Firewall-Einrichtung.

Comet Q ist in Tailscale integriert und ermöglicht Ihnen den Fernzugriff über das virtuelle Tailscale-Netzwerk.

Binden Sie einfach Comet Q und Ihr steuerndes Gerät an dasselbe Tailscale-Konto. Anschließend können Sie aus der Ferne auf Ihren Comet Q zugreifen, indem Sie seine **Tailscale virtual IP** in einem Webbrowser auf dem steuernden Gerät eingeben, ohne die GLKVM App zu installieren. Details finden Sie [hier](../../faq/remote_access_via_tailscale.md){target="_blank"}.

Nach dem Binden zeigt die Konsole das verknüpfte Tailscale-Konto an und schaltet erweiterte Funktionen wie Exit Node und Subnet Routes frei.

![tailscale enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-tailscale-enabled.png){class="glboxshadow" width=430}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"} erstellt verschlüsselte virtuelle Overlay-Netzwerke, um verteilte Geräte weltweit so zu verbinden, als befänden sie sich im selben lokalen Netzwerk.

Comet Q ist in ZeroTier integriert und ermöglicht Ihnen den Fernzugriff über das virtuelle ZeroTier-Netzwerk.

Treten Sie einfach mit Comet Q und Ihrem steuernden Gerät demselben ZeroTier-Netzwerk bei. Anschließend können Sie aus der Ferne auf Ihren Comet Q zugreifen, indem Sie seine **ZeroTier IP** in einem Webbrowser auf dem steuernden Gerät eingeben, ohne die GLKVM App zu installieren. Details finden Sie [hier](../../faq/remote_access_via_zerotier.md){target="_blank"}.

Nach dem Binden zeigt die Konsole die ZeroTier Network ID und Virtual IP an.

![zerotier enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-zerotier-enabled.png){class="glboxshadow" width=430}

### NetBird {#netbird}

[NetBird](https://netbird.io/){target="_blank"} ist eine Open-Source-Zero-Trust-Networking-Plattform, mit der Sie sichere private Netzwerke für den Einsatz zu Hause und im Unternehmen aufbauen können. Als WireGuard®-basiertes Overlay-Netzwerk ermöglicht NetBird sicheren Zugriff auf Ihre Geräte jederzeit und überall.

Comet Q verfügt über eine NetBird-Integration, die den Fernzugriff über das virtuelle NetBird-Netzwerk ermöglicht. Diese Funktion wurde für Comet Q mit Firmware v1.10.1 eingeführt.

Binden Sie einfach Comet Q und Ihr steuerndes Gerät an dasselbe NetBird-Konto. Anschließend können Sie aus der Ferne auf Ihren Comet Q zugreifen, indem Sie seine **NetBird virtual IP** in einem Webbrowser auf dem steuernden Gerät eingeben, ohne die GLKVM App zu installieren. Details finden Sie [hier](../../faq/remote_access_via_netbird.md){target="_blank"}.

Nach dem Binden zeigt die Konsole die NetBird Virtual IP an.

![netbird enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-netbird-enabled.png){class="glboxshadow" width=430}

## Help {#help}

Navigieren Sie in der Konsole zu **Help**. Hier finden Sie weitere Informationen zu GL.iNet KVM und Hilfedokumentation. Außerdem können Sie Protokolle zur Fehlerbehebung exportieren.

![help](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/help.png){class="glboxshadow"}

## Toolbar {#toolbar}

Navigieren Sie in der Konsole in die obere rechte Ecke, um auf die folgenden Werkzeuge zuzugreifen:

- [Collapse Toolbar](#collapse)
- [Fullscreen](#fullscreen)
- [Upgrade](#upgrade)
- [Verbindungsstatistik](#connection-stats)
- [Cloud Service](#cloud-service)
- [Abmelden](#logout)

### Collapse {#collapse}

Klicken Sie oben rechts auf das Symbol mit dem Aufwärtspfeil, um die Symbolleiste einzuklappen.

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse1.png){class="glboxshadow"}

Wenn die Symbolleiste eingeklappt ist, klicken Sie oben auf das Symbol mit dem Abwärtspfeil, um sie auszuklappen.

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse2.png){class="glboxshadow"}

### Fullscreen {#fullscreen}

Klicken Sie oben rechts auf das Vollbildsymbol (quadratisch), um in den Vollbildmodus zu wechseln.

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen1.png){class="glboxshadow"}

Um den Vollbildmodus zu verlassen, halten Sie die Taste **Esc** gedrückt oder klicken Sie oben rechts auf das Symbol zum Beenden des Vollbildmodus (gitterförmig).

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen2.png){class="glboxshadow"}

### Upgrade {#upgrade}

Klicken Sie oben rechts auf die Firmware-Version, um nach Updates zu suchen.

![firmware upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade1.png){class="glboxshadow"}

Im Pop-up-Fenster können Sie ein Online-Upgrade durchführen, wenn eine neuere Firmware verfügbar ist. Alternativ können Sie die neueste Firmware aus dem [Firmware Download Center](https://dl.gl-inet.com/kvm){target="_blank"} herunterladen und bei Bedarf ein lokales Upgrade durchführen.

![firmware upgrade 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade2.png){class="glboxshadow" width=434}

### Verbindungsstatistik {#connection-stats}

Connection Stats enthält ein Data Dashboard, das Latenz, Jitter und weitere Echtzeitmesswerte überwacht.

Klicken Sie auf das Listensymbol, um den Gerätestatus und die Echtzeitdaten anzuzeigen.

![data dashboard 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_1.png){class="glboxshadow"}

Klicken Sie auf das Diagrammsymbol, um statistische Daten wie Netzwerklatenz, Netzwerk-Jitter, Paketverlustrate, Echtzeit-Bildrate und Wiedergabeverzögerung anzuzeigen.

![data dashboard 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_2.png){class="glboxshadow"}

### Cloud Service {#cloud-service}

GL.iNet KVM Cloud ermöglicht Ihnen den Fernzugriff auf das gesteuerte Gerät. Details finden Sie [hier](../../faq/remote_access_via_cloud.md){target="_blank"}.

Sobald Ihr Comet Q an die Cloud gebunden ist, zeigt die Konsole den Cloud-Status wie folgt an.

![cloud service](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/cloud.png){class="glboxshadow"}

### Abmelden {#logout}

Klicken Sie zum Abmelden auf das Symbol Logout.

![layout](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/logout.png){class="glboxshadow"}

## Settings {#settings}

Klicken Sie in der Konsole in der Navigationsleiste auf das Symbol Settings, um die folgende Einstellungsseite zu öffnen. Diese Funktion wurde mit Firmware v1.10.1 eingeführt.

- [USB-Geräte](#usb-devices)
- [Voreinstellungen](#preferences)
- [Network](#network)
- [Security](#security)
- [Cloud](#cloud)
- [System](#system)

![Settings](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings.png){class="glboxshadow"}

### USB-Geräte {#usb-devices}

Unter USB Device werden alle emulierten USB-Geräte zentral verwaltet. Auf dieser Seite können Sie virtuelle Peripheriegeräte ein- oder ausschalten, um die Kompatibilität mit dem gesteuerten Host zu verbessern.

![USB Emulated Devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-usb-devices.png){class="glboxshadow"}

- **Microphone**

    Wenn das Mikrofon stummgeschaltet ist, können Sie auf Settings klicken und die Shortcuts an Ihre Nutzungsgewohnheiten anpassen. Halten Sie die zugewiesene Shortcut-Taste gedrückt, um zu sprechen; beim Loslassen wird das Mikrofon wieder stummgeschaltet.

    ![mic settings 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-1.png){class="glboxshadow" width=600}

    ![mic settings 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-2.png){class="glboxshadow" width=434}

- **Device Identity**

    Passen Sie die Identität des KVM an oder ändern Sie sie, wie sie vom gesteuerten Gerät erkannt wird. Beachten Sie, dass EDID und Geräteidentifikation synchronisiert bleiben. Wenn eines von beiden geändert wird, wird das andere automatisch aktualisiert, um eine korrekte Geräteerkennung sicherzustellen.

    ![device Identity](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/device-identity.png){class="glboxshadow" width=350}

### Voreinstellungen {#preferences}

Unter Preferences verwalten Sie Layout Preferences, System Settings und Device Screen.

![Preferences](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings_preferences.png){class="glboxshadow"}

- **Layout Preferences**: Sie können nach Bedarf festlegen, ob die Symbolleiste im Vollbildmodus und die Statusleiste im Fenstermodus angezeigt werden.

- **System Settings**: Passen Sie die Systemeinstellungen an, indem Sie den Tab Title des Browsers, die Language (Chinesisch, Englisch oder Japanisch), den Color Mode (Light oder Dark) und die Timezone entsprechend Ihrer Region auswählen.

- **Device Screen**: Sie können den Gerätebildschirm verwalten und eine Vorschau anzeigen. Verfügbare Einstellungen sind Time Format und Wallpaper.

### Network {#network}

Hier können Sie die Netzwerkdetails des Comet Q prüfen und ändern, z. B. Hostname und IP-Adresse.

![network](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-network.png){class="glboxshadow"}

- **Hostname**: Sie können den Geräte-Hostnamen direkt in der Konsole ändern.

- **Wireless**: Wenn Comet Q mit einem Wi-Fi-Netzwerk verbunden ist, werden hier IP-Adresse, Gateway und MAC-Adresse angezeigt.

    Um eine Verbindung zu einem anderen WLAN herzustellen, klicken Sie auf **Switch Network** und wählen Sie ein Netzwerk aus der Liste der verfügbaren Netzwerke aus. Alternativ klicken Sie auf **Join other network**, um die Netzwerkdaten manuell einzugeben.

    ![join wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-1.png){class="glboxshadow" width=500}

    Mit **Preset Wi-Fi** können Sie auch ein Netzwerk im Voraus speichern. Geben Sie dessen SSID ein, wählen Sie den Sicherheitstyp aus, geben Sie bei Bedarf das Passwort ein und klicken Sie auf **Save**.

    **Hinweis**: Es kann nur ein Netzwerk voreingestellt werden. Wenn das Gerät das voreingestellte WLAN erkennt, verbindet es sich zuerst damit.

    ![preset wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-2.png){class="glboxshadow" width=500}

### Security {#security}

Unter Security können Sie das Admin-Passwort ändern, die Zwei-Faktor-Authentifizierung aktivieren und ein TLS-Zertifikat anpassen.

![security](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-security.png){class="glboxshadow"}

- Admin-Passwort ändern

    ![change admin password](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/change-password.png){class="glboxshadow" width="434"}

- 2FA: Aktivieren Sie die Zwei-Faktor-Authentifizierung, um Ihr Konto zu schützen.

    ![2FA](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/2fa.png){class="glboxshadow" width="434"}

- TLS Certificate

    Das System verwendet das vorinstallierte Standardzertifikat für den Browserzugriff. Wenn Sie das TLS-Zertifikat für den Webbrowser-Zugriff anpassen möchten, klicken Sie unter TLS Certificate auf **Custom** und laden Sie anschließend Ihre **certificate file & private key file** hoch.

    ![TLS certificate custom](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/tls-certificate.png){class="glboxshadow" width=650}

### Cloud {#cloud}

Über Cloud können Sie per Cloud-Dienst aus der Ferne auf Ihr Gerät zugreifen und es verwalten.

Sie können Ihr Gerät direkt über eine URL an die Cloud binden. Unter **More Settings** stehen Bind With Code und Download App zur Verfügung. Bei Bedarf können Sie auch Disable verwenden.

![Cloud 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-1.png){class="glboxshadow"}

Nach erfolgreicher Bindung können Sie die Informationen zum gebundenen Cloud-Konto anzeigen. Klicken Sie auf **Access Cloud**, um Devices zu verwalten, oder auf **More Settings**, um den Dienst nach Bedarf zu deaktivieren oder die Bindung aufzuheben.

![Cloud 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-2.png){class="glboxshadow"}

Alternativ können Sie die oben genannten Verwaltungsvorgänge auch über Cloud Service in der oberen Symbolleiste ausführen.

### System {#system}

Unter System können Sie Folgendes konfigurieren:

![system](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-system.png){class="glboxshadow"}

- **System**: Klicken Sie auf **Reboot**, um das Gerät neu zu starten, oder auf **Reset**, um die aktuelle Gerätekonfiguration zu löschen und das Gerät erneut einzurichten.

- **Upgrade**: Sie können Beta Center aktivieren, um Beta-Firmwareupdates zu erhalten, oder über Local Upgrade eine lokale Datei manuell installieren.

    ![local Upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setthing_system_local_upgrade.png){class="glboxshadow" width=434}

- **Help & Support**: Mit Export Log Files können Sie die Laufzeitprotokolle des Geräts zur Fehlerbehebung und für den Kundendienst speichern. Help Document bietet Zugriff auf Benutzerhandbücher, FAQs und Dokumentation zur Fehlerbehebung.

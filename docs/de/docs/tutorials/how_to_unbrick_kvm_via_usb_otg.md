# KVM über USB OTG entbricken {#how-to-unbrick-kvm-via-usb-otg}

In dieser Anleitung wird erklärt, wie Sie ein GL.iNet KVM-Gerät über USB OTG entbricken. Diese Methode eignet sich, wenn das KVM-Gerät gebrickt ist und nicht über ein normales Firmware-Update oder den U-Boot-Safe-Mode wiederhergestellt werden kann.

**Hinweis:** Diese Methode gilt nur für GL-RMQ1 (Comet Q). Stellen Sie andere KVM-Modelle über U-Boot wieder her. Siehe [KVM mit U-Boot wiederherstellen](../faq/how_to_unbrick_kvm_via_u-boot.md).

## Unterstützte Modelle {#supported-models}

!!! note "Unterstützte Modelle"
    - GL-RMQ1 (Comet Q)

!!! note "Nicht unterstützte Modelle"
    - GL-RM1 (Comet)
    - GL-RM1PE (Comet PoE)
    - GL-RM10 (Comet Pro)
    - GL-RM10RC (Comet 5G)
    - GL-RM4PE (Comet X)

## Vorbereitung {#preparation}

Bereiten Sie für die Wiederherstellung Folgendes vor.

- Ein Computer mit Windows, macOS oder Ubuntu und einem USB-C-Anschluss für die Datenübertragung
- Ein Stift für die Reset-Öffnung

**Hinweis**

- Verbinden Sie den GL-RMQ1 nicht über sein fest integriertes USB-C-Kabel mit einem Netzteil.

- Sichern Sie vor dem Flashen der Firmware die Partition `factory`, um gerätespezifische Daten wie MAC-Adresse und Zertifikat zu erhalten. Wenn die Weboberfläche weiterhin erreichbar ist, gehen Sie zu **Toolbox** -> **Terminal**, klicken Sie auf **Access** und führen Sie den folgenden Befehl aus:

      ```
      dd if=/dev/mtd6 of=/userdata/media/factory.bin
      ```

      Die Sicherungsdatei erscheint unter **Virtual Media** und kann auf Ihren lokalen Computer heruntergeladen werden.

- Trennen Sie das USB-C-Kabel zwischen GL-RMQ1 und Computer während der Wiederherstellung nicht. Andernfalls kann das Gerät beschädigt werden.

## Schritte zum Entbricken {#unbrick-steps}

### Windows {#windows}

1. Laden Sie die U-Boot-Firmware für Ihr GL-RMQ1-Gerät [hier](https://dl.gl-inet.com/kvm/rmq1/stable) auf Ihren Computer herunter (wählen Sie **DOWNLOAD FOR USB OTG**).

      ![rmq1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/rmq1-usbotg.png){class="glboxshadow"}

2. Installieren Sie die USB-Treiber:

      1. Laden Sie das Treiberpaket [hier](https://fw.gl-inet.com/tools/ax/Driver_V1.20.46.1.7z) auf Ihren Computer herunter und entpacken Sie es in ein beliebiges Verzeichnis.

      2. Doppelklicken Sie auf die Datei `DriverSetup.exe`, um das Installationsprogramm auszuführen.

         ![driver-1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-1.png){class="glboxshadow"}

         ![driver-2](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-2.png){class="glboxshadow"}

         ![driver-3](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-3.png){class="glboxshadow"}

3. Installieren Sie das AXDL-Tool.

      1. Laden Sie AXDL [hier](https://fw.gl-inet.com/tools/ax/AXDL_V1.24.22.1.7z) auf Ihren Computer herunter und entpacken Sie es in ein leicht erreichbares Verzeichnis.

      2. Doppelklicken Sie auf die Datei `AXDL.exe`, um das Flashing-Tool auszuführen.

         ![axdl-1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-1.png){class="glboxshadow"}

4. Optional: Soll das Gerät nach dem Flashen automatisch neu starten, öffnen Sie das AXDL-Fenster und gehen Sie zu **Settings** -> **Options**. Aktivieren Sie **Reboot to normal after download** und klicken Sie auf **OK**. Wenn Sie die Option nicht aktivieren, warten Sie, bis AXDL `Passed` anzeigt. Trennen Sie dann das USB-C-Kabel zwischen dem GL-RMQ1 und dem Computer und schließen Sie es wieder an, um das Gerät neu zu starten.

      ![AXDL](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/enable_reboot.png){class="glboxshadow"}

5. Öffnen Sie das AXDL-Fenster, klicken Sie auf `load.axp` und wählen Sie die in Schritt 1 heruntergeladene Firmware aus, um sie zu laden.

      ![axdl-2](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-2.png){class="glboxshadow"}

      Klicken Sie auf `Start downloading`.

      ![axdl-3](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-3.png){class="glboxshadow"}

6. Schalten Sie den GL-RMQ1 aus. Führen Sie einen Stift in die RESET-Öffnung an der Unterseite ein und **halten Sie die Taste gedrückt, während Sie den GL-RMQ1 über das mitgelieferte USB-C-Kabel mit Ihrem Computer verbinden**.

      Wenn in der Statusspalte `Downloading...` angezeigt wird, lassen Sie die RESET-Taste los.

      ![axdl-4](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-4.png){class="glboxshadow"}

7. Warten Sie, bis das AXDL-Tool `Passed` anzeigt. Damit wird bestätigt, dass der Flashvorgang abgeschlossen ist.

      ![axdl-5](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-5.png){class="glboxshadow"}

### macOS / Linux {#macos-linux}

Das offizielle AXDL-Tool ist nur für Windows verfügbar. Unter macOS und Linux können Sie axdl-rs verwenden, einen quelloffenen, inoffiziellen Axera Image Downloader in Rust.

1. Installieren Sie die Rust-Toolchain über [rustup](https://rustup.rs/)

2. Laden Sie die U-Boot-Firmware für Ihr GL-RMQ1-Gerät [hier](https://dl.gl-inet.com/kvm/rmq1/stable) auf Ihren Computer herunter (wählen Sie **DOWNLOAD FOR USB OTG**).

      ![rmq1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/rmq1-usbotg.png){class="glboxshadow"}

3. Klonen Sie das Quellcode-Repository und wechseln Sie in dessen Verzeichnis. Dieser Schritt ist sowohl unter macOS als auch unter Linux erforderlich. Stellen Sie sicher, dass Git installiert ist, und führen Sie dann Folgendes aus:

      ```bash
      git clone https://github.com/gl-inet/axdl-rs.git
      cd axdl-rs
      ```

      Führen Sie die weiteren Befehle in diesem Verzeichnis aus.

4. Installieren Sie die plattformspezifischen Abhängigkeiten:

      - **Linux (Debian-basiert)**

         ```
         sudo apt install -y libudev-dev libusb-1.0-0-dev
         ```
         Konfigurieren Sie udev-Regeln, damit normale Benutzer auf das Gerät zugreifen können:

         ```
         # udev-Regeldatei in das Systemverzeichnis kopieren
         sudo cp 99-axdl.rules /etc/udev/rules.d/

         # udev-Regeln neu laden, damit die Aenderungen wirksam werden
         sudo udevadm control --reload
         ```

         Wenn der Benutzer nicht Mitglied der Gruppe `plugdev` ist, fügen Sie ihn bitte der Gruppe hinzu und melden Sie sich danach erneut an, damit die Änderung wirksam wird.

         ```
         sudo usermod -a -G plugdev $USER
         ```

      - **macOS**

         Installieren Sie `libusb` über `brew`, um die USB-Kommunikation mit KVM-Geräten zu ermöglichen:

         ```
         brew install libusb
         ```

5. Erstellen Sie das Tool `axdl-cli` auf der jeweiligen Plattform:

      ```bash
      cargo build --bin axdl-cli --package axdl-cli
      ```

6. Geben Sie den folgenden Befehl ein, um die Firmware zu flashen. Ersetzen Sie ` /path/to/firmware.axp ` bitte durch den tatsächlichen Pfad zu Ihrer heruntergeladenen Firmwaredatei.

      ```
      cargo run --bin axdl-cli --package axdl-cli -- --file /path/to/firmware.axp --wait-for-device
      ```

      Das Tool zeigt `Waiting for device to be ready` an und wechselt in einen Wartezustand.

7. Schalten Sie den GL-RMQ1 aus. Führen Sie einen Stift in die RESET-Öffnung an der Unterseite ein und **halten Sie die Taste gedrückt, während Sie den GL-RMQ1 über das mitgelieferte USB-C-Kabel mit Ihrem Computer verbinden**.

8. Warten Sie, bis der Flashvorgang abgeschlossen ist.

      Nach dem Flashen sollte das Terminal eine Ausgabe ähnlich dem folgenden Beispiel anzeigen. Compilerwarnungen können Sie ignorieren.

      ```
      $ cargo run --bin axdl-cli --package axdl-cli -- --file glkvm-RMQ1-nand-1.8.1-0518-1779101289.axp --wait-for-device
      warning: `axdl` (lib) generated 6 warnings
         Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.07s
         Running `target/debug/axdl-cli --file glkvm-RMQ1-nand-1.8.1-0518-1779101289.axp --wait-for-device`
      Waiting for the device to be ready
      Loading the AXP image configuration
      Start download
      Handshaking with the device
      Downloading the flash downloaders
      [00:00:03] [############################################################################]
      Downloading the partition table
      Skipping partition: FACTORY (excluded by default)
      Downloading image DDRINIT
      Downloading image UBOOT
      Downloading image LOGO
      Downloading image DTB
      Downloading image KERNEL
      Downloading image RECOVERY
      Downloading image MEDIA
      Downloading image ROOTFS
      [00:00:26] [############################################################################]
      Downloading image SPL
      Done
      ```

      Wenn das Gerät nach dem Flashen nicht automatisch neu startet, schalten Sie den GL-RMQ1 aus und wieder ein, damit er mit der neuen Firmware startet.

---

Noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.

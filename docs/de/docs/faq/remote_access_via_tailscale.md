# So greifen Sie über Tailscale remote auf KVM zu {#how-to-access-kvm-remotely-via-tailscale}

GL.iNet KVM integriert Tailscale, sodass Sie es für den Fernzugriff an das virtuelle Tailscale-Netzwerk binden können. Die GLKVM App muss dafür nicht installiert und der Cloud-Dienst nicht verwendet werden. Das ist besonders nützlich, wenn auf Ihrem steuernden Gerät kein Windows, macOS, Android oder iOS läuft und die GLKVM App daher nicht installiert werden kann, oder wenn Sie die GLKVM App beziehungsweise den Cloud-Dienst nicht nutzen möchten.

Führen Sie die folgenden Schritte aus, um über Tailscale remote auf Ihr GL.iNet KVM zuzugreifen.

## KVM an Tailscale binden {#bind-kvm-to-tailscale}

**Bevor Sie beginnen, verbinden Sie Ihr KVM und das steuernde Gerät mit demselben lokalen Netzwerk.**

1. Öffnen Sie auf dem steuernden Gerät einen Browser. Chrome oder Edge wird wegen besserer Kompatibilität empfohlen.

2. Melden Sie sich lokal per Domain oder IP-Adresse bei Ihrer KVM-Konsole an. Hier verwenden wir die Standarddomain als Beispiel.

    Geben Sie `glkvm.local` in die Adressleiste ein. Sie werden zur GLKVM-Anmeldeseite weitergeleitet. Geben Sie Ihr Admin-Passwort ein.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

3. Gehen Sie nach der Anmeldung zu **Apps Center** -> **Tailscale**. Aktivieren Sie Tailscale und klicken Sie auf **Bind Device**.

    ![enable tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enable_tailscale.png){class="glboxshadow"}

4. Sie werden zur Tailscale-Anmeldeseite weitergeleitet. Geben Sie Ihre E-Mail-Adresse ein, um sich anzumelden.

    ![log in tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

5. Nach der Anmeldung meldet die Seite, dass das Gerät glkvm mit Ihrem Tailnet verbunden werden soll. Klicken Sie auf **Connect**.

    ![connect kvm to tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_kvm_to_tailscale.png){class="glboxshadow"}

    Ihr KVM-Gerät wird anschließend erfolgreich an Ihr Tailnet gebunden.

    ![bind kvm successful](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_kvm_successful.png){class="glboxshadow"}

6. Sie werden zu Ihrer Tailscale-Konsole weitergeleitet, in der ein Gerät mit der Bezeichnung **glkvm** unter **Machines** angezeigt wird.

    ![tailscale console 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_1.png){class="glboxshadow"}

## Steuerndes Gerät binden {#bind-the-controlling-device}

Das folgende Beispiel zeigt, wie ein Windows-Laptop als steuerndes Gerät an das Tailscale-Netzwerk gebunden wird.

1. Installieren Sie Tailscale auf Ihrem Laptop über [diesen Link](https://tailscale.com/download){target="_blank"}.

2. Führen Sie Tailscale auf dem Laptop aus und melden Sie sich mit derselben E-Mail-Adresse an.

    ![log in tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

3. Nach der Anmeldung meldet die Seite, dass der Laptop (also das steuernde Gerät) mit Ihrem Tailnet verbunden werden soll. Klicken Sie auf **Connect**.

    ![connect pc to tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_pc_to_tailscale.png){class="glboxshadow"}

    Ihr Laptop wird anschließend erfolgreich an Ihr Tailnet gebunden.

    ![bind pc successful](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_pc_successful.png){class="glboxshadow"}

4. Sie werden zu Ihrer Tailscale-Konsole weitergeleitet, in der auch das steuernde Gerät unter **Machines** angezeigt wird.

    ![tailscale console 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_2.png){class="glboxshadow"}

## Fernzugriff über Tailscale {#remote-access-via-tailscale}

Klicken Sie in der Tailscale-Konsole auf die **Address** des glkvm (`100.104.185.26` in diesem Beispiel).

![get vittual ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/get_vitual_ip.png){class="glboxshadow"}

Es werden vier Werte angezeigt:

- glkvm (Gerätename)
- glkvm.tail1fd0.ts.net (von Tailscale zugewiesene Domain)
- fd7a:115c:a1e0:301:b92f (virtuelle IPv6)
- 100.104.185.26 (virtuelle IPv4).

Diese Werte werden von Tailscale zur Geräteidentifikation und Kommunikation im virtuellen Netzwerk zugewiesen. Sie können über die von Tailscale zugewiesene Domain, die virtuelle IPv4-Adresse oder die virtuelle IPv6-Adresse remote auf Ihr KVM-Gerät zugreifen.

Beispiel mit der virtuellen IPv4-Adresse:

1. Kopieren Sie die virtuelle IPv4-Adresse Ihres KVM-Geräts.

2. Öffnen Sie einen neuen Tab und fügen Sie die IP-Adresse in die Adressleiste ein.

    ![access vitual ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enter_vitual_ip.png){class="glboxshadow"}

    Möglicherweise wird eine Datenschutzwarnung angezeigt. [Warum wird diese Datenschutzwarnung angezeigt?](privacy_error_from_your_browser.md){target="_blank"}

    ![privacy error](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/privacy_error.png){class="glboxshadow"}

    Klicken Sie auf **Advanced** und anschließend auf **Proceed to 100.104.185.26**. Sie werden zur GLKVM-Anmeldeseite weitergeleitet.

    ![proceed](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/proceed.png){class="glboxshadow"}

3. Geben Sie Ihr Admin-Passwort ein, um sich anzumelden. Sie können nun über die virtuelle Tailscale-IP auf Ihr GL.iNet KVM und das gesteuerte Gerät zugreifen.

    ![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/remote_access_via_tailscale.png){class="glboxshadow"}

## KVM als Exit Node einrichten {#set-up-kvm-as-an-exit-node}

Wenn Sie über Tailscale remote auf Ihr KVM zugreifen, können Sie das KVM zusätzlich als **Exit Node** konfigurieren, um den Internetverkehr Ihres steuernden Geräts über das Netzwerk des KVM zu leiten. Diese Einrichtung ist nicht erforderlich, wenn Sie lediglich über Tailscale remote auf die KVM-Konsole zugreifen möchten.

Führen Sie die folgenden Schritte aus, um **glkvm** als Tailscale-Exit-Node einzurichten. In diesem Beispiel verwenden wir einen Laptop als steuerndes Gerät.

Stellen Sie vor Beginn sicher, dass Ihr KVM und Ihr Laptop mit demselben Tailscale-Netzwerk verbunden sind und das KVM über eine Internetverbindung verfügt.

1. Melden Sie sich bei Ihrer KVM-Konsole an und gehen Sie zu **Apps Center** -> **Tailscale**. Aktivieren Sie das Kontrollkästchen **Run** neben **Exit Node**.

    ![exit node 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-1.png){class="glboxshadow"}

2. Öffnen Sie die [Tailscale-Administrationskonsole](https://login.tailscale.com/admin/machines) und suchen Sie Ihr KVM-Gerät in der Geräteliste. Unter seinem Namen sollte die Kennzeichnung **Exit Node** erscheinen.

    ![exit node 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-2.png){class="glboxshadow"}

    Klicken Sie rechts auf das Drei-Punkte-Symbol und wählen Sie **Edit exit node**.

    ![exit node 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-3.png){class="glboxshadow"}

    Aktivieren Sie **Allow exit node routing for glkvm** und klicken Sie anschließend auf **Save**.

    ![exit node 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-4.png){class="glboxshadow"}

    Sobald die Änderungen übernommen wurden, wird die Kennzeichnung **Exit Node** unter dem Gerätenamen **glkvm** blau angezeigt.

    ![exit node 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-5.png){class="glboxshadow"}

3. Wählen Sie glkvm als Exit Node für Ihren Laptop aus.

    Starten Sie Tailscale auf Ihrem Laptop. Das Tailscale-Symbol erscheint unten rechts im Infobereich der Taskleiste.

    Klicken Sie mit der rechten Maustaste auf das Symbol, klicken Sie auf **Exit nodes** und wählen Sie glkvm aus.

    ![exit node 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-6.png){class="glboxshadow" width=500}

    Der gesamte Internetverkehr Ihres Laptops wird nun über glkvm geleitet.

4. Testen Sie die Verbindung.

    1. Öffnen Sie auf Ihrem Laptop einen Webbrowser und rufen Sie [ipcheck.ing](https://ipcheck.ing/) oder eine andere Website zur IP-Abfrage auf. Die Seite zeigt die öffentliche IP-Adresse Ihres Tailscale-Exit-Nodes an. Damit wird bestätigt, dass der Laptop über den Exit Node auf das Internet zugreift (in diesem Beispiel glkvm in Hongkong).

        ![test connectivity 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-1.png){class="glboxshadow" width=600}

    2. Drücken Sie `Win+R`, geben Sie `cmd` ein und drücken Sie die Eingabetaste, um die Eingabeaufforderung zu öffnen. Führen Sie anschließend `tracert google.com` aus, um die Route zu Google nachzuverfolgen. In diesem Beispiel ist glkvm der erste Hop. Dies zeigt, dass der Testverkehr über das KVM als Exit Node geleitet wird.

        ![test connectivity 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-2.png){class="glboxshadow"}

    3. Deaktivieren Sie die Verwendung des Exit Nodes für einen Vergleichstest.

        Klicken Sie mit der rechten Maustaste auf das Tailscale-Symbol unten rechts im Infobereich der Taskleiste, klicken Sie auf **Exit nodes** und wählen Sie **None**, um den Exit Node nicht mehr zu verwenden.

        ![test connectivity 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-3.png){class="glboxshadow" width=500}

        Öffnen Sie einen neuen Browser-Tab und rufen Sie [ipcheck.ing](https://ipcheck.ing/) oder einen anderen Dienst zur IP-Abfrage auf. Die Seite zeigt nun Ihre lokale öffentliche IP-Adresse an. Damit wird bestätigt, dass Ihr Laptop stattdessen über Ihre lokale Verbindung auf das Internet zugreift (in diesem Beispiel in Bogotá).

        ![test connectivity 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-4.png){class="glboxshadow" width=600}

Weitere Informationen finden Sie unter [Exit Nodes (gesamten Datenverkehr weiterleiten)](https://tailscale.com/docs/features/exit-nodes).

??? note "Was kann ich tun, wenn ich nach der Auswahl des KVM als Exit Node nicht auf das Internet zugreifen kann?"

    Wenn Websites nicht geladen werden, nachdem Sie Ihr KVM als Exit Node ausgewählt haben, liegt möglicherweise ein Problem mit der DNS-Auflösung vor.

    Öffnen Sie auf dem Laptop die Tailscale-App, gehen Sie zu **Settings** und deaktivieren Sie **Tailscale DNS**.

    ![tailscale settings 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale-settings.png){class="glboxshadow"}

    Versuchen Sie erneut, eine Website zu öffnen. Durch das Deaktivieren von **Tailscale DNS** wird der Exit Node nicht deaktiviert.

## Subnetzrouten einrichten {#set-up-subnet-routes}

Wenn Sie über Tailscale remote auf Ihr KVM zugreifen, können Sie zusätzlich **Subnet Routes** aktivieren, um auf andere Geräte im lokalen Netzwerk des KVM zuzugreifen, auch wenn Tailscale auf diesen Geräten nicht installiert ist. Diese Einrichtung ist nicht erforderlich, wenn Sie lediglich über Tailscale remote auf die KVM-Konsole zugreifen möchten.

In diesem Beispiel ist das KVM mit einem Flint 3 (GL-BE9300)-Router im Subnetz `192.168.8.0/24` verbunden. Als steuerndes Gerät verwenden wir einen Laptop.

Stellen Sie vor Beginn sicher, dass Ihr KVM und Ihr Laptop mit demselben Tailscale-Netzwerk verbunden sind.

1. Melden Sie sich bei Ihrer KVM-Konsole an und gehen Sie zu **Apps Center** -> **Tailscale**. Aktivieren Sie das Kontrollkästchen **Run** neben **Subnet Routes**.

    ![subnet 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-1.png){class="glboxshadow"}

    Prüfen Sie, ob das angezeigte Subnetz dem lokalen Netzwerk entspricht, auf das Sie zugreifen möchten (in diesem Beispiel `192.168.8.0/24`).

2. Öffnen Sie die [Tailscale-Administrationskonsole](https://login.tailscale.com/admin/machines) und suchen Sie Ihr KVM in der Geräteliste.

    ![subnet 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-2.png){class="glboxshadow"}

    Klicken Sie rechts auf das Drei-Punkte-Symbol und wählen Sie **Edit subnet routes**.

    ![subnet 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-3.png){class="glboxshadow"}

    Wählen Sie das Subnetz aus, auf das Sie zugreifen möchten, und klicken Sie anschließend auf **Save**, um es freizugeben.

    ![subnet 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-4.png){class="glboxshadow"}

    Sobald die Änderungen übernommen wurden, wird die Kennzeichnung **Subnets** unter dem Gerätenamen **glkvm** blau angezeigt.

    ![subnet 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-5.png){class="glboxshadow"}

3. Öffnen Sie auf Ihrem Laptop einen Webbrowser und rufen Sie `http://192.168.8.1` auf. Wenn die Web-Administrationsoberfläche des Flint 3 geladen wird, haben Sie erfolgreich über die Subnetzroute des KVM auf den Router zugegriffen.

    Um auf andere Geräte im angekündigten Subnetz zuzugreifen, verwenden Sie deren lokale IP-Adressen und die entsprechenden Dienstports. Die Zielgeräte müssen den Zugriff auf diese Dienste zulassen.

    ![subnet 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-6.png){class="glboxshadow"}

---

Noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.

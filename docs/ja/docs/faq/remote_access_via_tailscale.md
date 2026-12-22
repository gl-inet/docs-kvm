# Tailscale 経由で KVM にリモートでアクセスする方法 {#how-to-access-kvm-remotely-via-tailscale}

GL.iNet KVM は Tailscale を統合し、リモート アクセスのために Tailscale 仮想ネットワークにバインドできるようにします。GLKVM アプリをインストールしたり、クラウド サービスを使用したりする必要はありません。これは、制御側デバイスが Windows、macOS、Android、または iOS を実行していない場合（したがって、GLKVM アプリをインストールできない場合）、または GLKVM アプリやクラウド サービスを使用したくない場合に特に便利です。

Tailscale 経由で GL.iNet KVM にリモート アクセスするには、次の手順に従います。

## KVM を Tailscale にバインド {#bind-kvm-to-tailscale}

**始める前に、KVM と制御側デバイスを同じローカル ネットワークに接続してください。**

1. 制御側デバイスでブラウザを開きます。互換性を高めるために Chrome または Edge をお勧めします。

2. ドメインまたは IP アドレスを使用して、ローカルで KVM コンソールにログインします。ここでは例としてデフォルトのドメインを使用します。

    アドレスバーに「`glkvm.local`」と入力します。 GLKVM ログイン ページが表示されます。管理者パスワードを入力します。

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

3. ログイン後、**Apps Center** -> **Tailscale** に進みます。 Tailscale を有効にして、**Bind Device** をクリックします。

    ![enable tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enable_tailscale.png){class="glboxshadow"}

4. Tailscale ログイン ページが表示されます。メールアドレスを入力してログインします。

    ![log in tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

5. ログイン後、デバイス glkvm をテールネットに接続しようとしていることがページに表示されます。 「**Connect**」をクリックします。

    ![connect kvm to tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_kvm_to_tailscale.png){class="glboxshadow"}

    KVM デバイスはテールネットに正常にバインドされます。

    ![bind kvm successful](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_kvm_successful.png){class="glboxshadow"}

6. Tailscale コンソールにリダイレクトされ、**glkvm** というラベルのデバイスが **Machines** の下に表示されます。

    ![tailscale console 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_1.png){class="glboxshadow"}

## 制御側デバイスをバインドする {#bind-the-controlling-device}

以下の例は、Windows ラップトップ（制御側デバイスとして）を Tailscale ネットワークにバインドする方法を示しています。

1. [ここから](https://tailscale.com/download){target="_blank"}からラップトップにTailscaleをインストールします。

2. ラップトップで Tailscale を実行し、同じ電子メールでログインします。

    ![log in tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

3. ログイン後、ラップトップ（制御側デバイスなど）をテールネットに接続しようとしていることがページに表示されます。 「**Connect**」をクリックします。

    ![connect pc to tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_pc_to_tailscale.png){class="glboxshadow"}

    ラップトップはテールネットに正常にバインドされます。

    ![bind pc successful](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_pc_successful.png){class="glboxshadow"}

4. Tailscale コンソールにリダイレクトされ、制御側デバイスも **Machines** の下に表示されます。

    ![tailscale console 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_2.png){class="glboxshadow"}

## Tailscale 経由のリモート アクセス {#remote-access-via-tailscale}

Tailscale コンソールで、glkvm の **Address** （この例では `100.104.185.26`）をクリックします。

![get vittual ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/get_vitual_ip.png){class="glboxshadow"}

次の 4 つの値が表示されます。

- glkvm（デバイス名）
- glkvm.tail1fd0.ts.net（Tailscale が割り当てたドメイン）
- fd7a:115c:a1e0:301:b92f（仮想 IPv6）
- 100.104.185.26（仮想 IPv4）。

これらは、デバイスの識別と仮想ネットワーク通信のために Tailscale によって割り当てられます。 Tailscale が割り当てたドメイン、仮想 IPv4 および仮想 IPv6 を使用して、KVM デバイスにリモート アクセスできます。

仮想 IPv4 を例に挙げます。

1. KVM デバイスの仮想 IPv4 アドレスをコピーします。

2. 新しいタブを開き、IP アドレスをアドレス バーに貼り付けます。

    ![access vitual ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enter_vitual_ip.png){class="glboxshadow"}

    A プライバシー エラーが表示される場合があります。 [このプライバシー エラーが発生するのはなぜですか？](privacy_error_from_your_browser.md){target="_blank"}

    ![privacy error](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/privacy_error.png){class="glboxshadow"}

    **Advanced** をクリックし、**100.104.185.26 に進みます**。 GLKVM ログイン ページにリダイレクトされます。

    ![proceed](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/proceed.png){class="glboxshadow"}

3. 管理者パスワードを入力してログインします。これで、Tailscale 仮想 IP を介して、GL.iNet KVM および被制御デバイスにアクセスできるようになります。

    ![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/remote_access_via_tailscale.png){class="glboxshadow"}

## KVM を出口ノードとして設定する {#set-up-kvm-as-an-exit-node}

Tailscale 経由で KVM にリモートアクセスする際に、KVM を**出口ノード**として設定すると、制御側デバイスのインターネットトラフィックを KVM のネットワーク経由で転送することもできます。Tailscale 経由で KVM コンソールにリモートアクセスするだけの場合、この設定は不要です。

以下の手順で、**glkvm** を Tailscale の出口ノードとして設定します。この例では、制御側デバイスとしてラップトップを使用します。

始める前に、KVM とラップトップが同じ Tailscale ネットワークに接続されており、KVM がインターネットに接続されていることを確認してください。

1. KVM コンソールにログインし、**Apps Center** -> **Tailscale** に進みます。**Exit Node** の横にある **Run** チェックボックスをオンにします。

    ![exit node 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-1.png){class="glboxshadow"}

2. [Tailscale 管理コンソール](https://login.tailscale.com/admin/machines)を開き、マシン一覧で KVM デバイスを見つけます。デバイス名の下に **Exit Node** ラベルが表示されます。

    ![exit node 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-2.png){class="glboxshadow"}

    右側の3点アイコンをクリックし、**Edit exit node** を選択します。

    ![exit node 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-3.png){class="glboxshadow"}

    **Allow exit node routing for glkvm** を選択し、**Save** をクリックします。

    ![exit node 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-4.png){class="glboxshadow"}

    変更が適用されると、**glkvm** デバイス名の下にある **Exit Node** ラベルが青色になります。

    ![exit node 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-5.png){class="glboxshadow"}

3. ラップトップの出口ノードとして glkvm を選択します。

    ラップトップで Tailscale を起動します。画面右下のシステムトレイに Tailscale アイコンが表示されます。

    アイコンを右クリックし、**Exit nodes** をクリックして glkvm を選択します。

    ![exit node 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-6.png){class="glboxshadow" width=500}

    これで、ラップトップからのすべてのインターネットトラフィックが glkvm を経由します。

4. 接続をテストします。

    1. ラップトップで Web ブラウザを開き、[ipcheck.ing](https://ipcheck.ing/) または他の IP アドレス確認サイトにアクセスします。Tailscale の出口ノードのパブリック IP アドレスが表示され、ラップトップが出口ノード経由でインターネットにアクセスしていることを確認できます。この例では、香港にある glkvm を使用しています。

        ![test connectivity 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-1.png){class="glboxshadow" width=600}

    2. `Win+R` を押し、`cmd` と入力して Enter キーを押し、コマンドプロンプトを開きます。次に、`tracert google.com` を実行して Google への経路を確認します。この例では、最初のホップが glkvm であり、テスト用のトラフィックが KVM の出口ノードを経由していることがわかります。

        ![test connectivity 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-2.png){class="glboxshadow"}

    3. 比較テストのために出口ノードの接続を解除します。

        画面右下のシステムトレイにある Tailscale アイコンを右クリックし、**Exit nodes** をクリックして **None** を選択すると、出口ノードの使用を停止できます。

        ![test connectivity 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-3.png){class="glboxshadow" width=500}

        ブラウザで新しいタブを開き、[ipcheck.ing](https://ipcheck.ing/) または他の IP アドレス確認サービスにアクセスします。今度はローカル接続のパブリック IP アドレスが表示され、ラップトップが出口ノードではなくローカル接続経由でインターネットにアクセスしていることを確認できます。この例では、ボゴタの IP アドレスが表示されます。

        ![test connectivity 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-4.png){class="glboxshadow" width=600}

詳細については、[出口ノード（すべてのトラフィックをルーティング）](https://tailscale.com/docs/features/exit-nodes)を参照してください。

??? note "KVM を出口ノードとして選択した後、インターネットにアクセスできない場合はどうすればよいですか？"

    KVM を出口ノードとして選択した後に Web サイトが読み込まれない場合は、DNS 名前解決に問題がある可能性があります。

    ラップトップで Tailscale アプリを開き、**Settings** に進んで **Tailscale DNS** を無効にします。

    ![tailscale settings 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale-settings.png){class="glboxshadow"}

    Web サイトをもう一度開いてみてください。**Tailscale DNS** を無効にしても、出口ノードは無効になりません。

## サブネットルートを設定する {#set-up-subnet-routes}

Tailscale 経由で KVM にリモートアクセスする際に、**サブネットルート**を有効にすると、KVM のローカルネットワーク上にある他のデバイスにもアクセスできます。アクセス先のデバイスに Tailscale がインストールされている必要はありません。Tailscale 経由で KVM コンソールにリモートアクセスするだけの場合、この設定は不要です。

この例では、KVM は `192.168.8.0/24` サブネット上の Flint 3（GL-BE9300）ルーターに接続されており、制御側デバイスとしてラップトップを使用します。

始める前に、KVM とラップトップが同じ Tailscale ネットワークに接続されていることを確認してください。

1. KVM コンソールにログインし、**Apps Center** -> **Tailscale** に進みます。**Subnet Routes** の横にある **Run** チェックボックスをオンにします。

    ![subnet 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-1.png){class="glboxshadow"}

    表示されているサブネットが、アクセスするローカルネットワークと一致していることを確認します（この例では `192.168.8.0/24`）。

2. [Tailscale 管理コンソール](https://login.tailscale.com/admin/machines)を開き、マシン一覧で KVM を見つけます。

    ![subnet 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-2.png){class="glboxshadow"}

    右側の3点アイコンをクリックし、**Edit subnet routes** を選択します。

    ![subnet 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-3.png){class="glboxshadow"}

    アクセスするサブネットを選択し、**Save** をクリックして承認します。

    ![subnet 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-4.png){class="glboxshadow"}

    変更が適用されると、**glkvm** デバイス名の下にある **Subnets** ラベルが青色になります。

    ![subnet 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-5.png){class="glboxshadow"}

3. ラップトップで Web ブラウザを開き、`http://192.168.8.1` にアクセスします。Flint 3 の Web 管理画面が読み込まれれば、KVM のサブネットルート経由でルーターにアクセスできています。

    広告されたサブネット上の他のデバイスにアクセスするには、各デバイスのローカル IP アドレスと適切なサービスポートを使用します。アクセス先のデバイスで、それらのサービスへのアクセスが許可されている必要があります。

    ![subnet 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-6.png){class="glboxshadow"}

---

まだ質問がありますか？ [コミュニティ フォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} にアクセスしてください。

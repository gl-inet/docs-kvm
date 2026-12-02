# U-Boot で KVM を復旧する方法 {#how-to-unbrick-kvm-via-u-boot}

DIY プロジェクトや間違ったファームウェアのフラッシュが原因で KVM をブリックした場合、KVM は正しく電源を入れることができない可能性があります。この場合、U-Boot フェイルセーフを使用してファームウェアを再インストールできます。

**注意：** GL-RMQ1（Comet Q）は U-Boot によるファームウェアの書き込みに対応していません。USB OTG で復旧してください。手順は[USB OTG 経由で KVM を解除する方法](../tutorials/how_to_unbrick_kvm_via_usb_otg.md)を参照してください。

## 対応モデル {#supported-models}

!!! note "対応モデル"
    - GL-RM1 (Comet)
    - GL-RM1PE (Comet PoE)
    - GL-RM10 (Comet Pro)
    - GL-RM10RC (Comet 5G)
    - GL-RM4PE (Comet X)

!!! note "非対応モデル"
    - GL-RMQ1 (Comet Q)

## 準備 {#preparation}

復旧に必要なものを用意してください。

- イーサネットポートを備えたコンピューター。ポートがない場合は、USB イーサネットアダプターも必要です。
- KVM 用の電源アダプター
- Reset ボタンの穴に差し込むピン

## 復旧手順 {#unbrick-steps}

ブリック解除の失敗を避けるために、以下の手順に厳密に従ってください。

1. [KVM ファームウェアダウンロードセンター](https://dl.gl-inet.com/kvm){target="_blank"}からファームウェアをコンピューターにダウンロードしてください。

2. KVM の電源を取り外します。コンピュータを KVM の Ethernet ポートに接続します。

3. リセット ボタンをしっかりと押し続け、**同時に KVM** の電源を入れます。 **以下に示すお使いのモデルの合図に従って、Reset ボタンを放します。** タッチスクリーン搭載機では、画面に指示が表示されてからボタンを放してください。

    !!! note "デバイスモデル別の LED 点滅パターン"

        - **Comet (GL-RM1)**: リセットボタンを押し続けると、青色の LED が 5 回点滅します。5 回の点滅後にリセットボタンを放すと、青色の LED が点灯したままになります。

        - **Comet PoE (GL-RM1PE)**: リセットボタンを押し続けると、青色の LED が 5 回点滅します。5 回の点滅後にリセットボタンを放すと、青色の LED が点灯したままになります。

        - **Comet Pro (GL-RM10)**: Reset ボタンを約 5 秒間押し続け、その間に KVM の電源を入れます。画面の指示が表示されてからボタンを放すと、U-Boot モードに入ります。

        - **Comet 5G (GL-RM10RC)**: Reset ボタンを約 5 秒間押し続け、その間に KVM の電源を入れます。画面の指示が表示されてからボタンを放すと、U-Boot モードに入ります。

        - **Comet X (GL-RM4PE)**: Reset ボタンを約 5 秒間押し続け、その間に KVM の電源を入れます。画面の指示が表示されてからボタンを放すと、U-Boot モードに入ります。

4. コンピューターの IP アドレスを手動で **192.168.1.2** に設定します。以下のさまざまなオペレーティング システムのステップバイステップ ガイドをご確認ください。

    ??? "Windows 7 / Windows 10"

        1. **Control Panel** -> **Network and Internet** -> **Network and Sharing Center** -> **アダプター設定の変更** に移動します。

        2. **Local Area Connection** -> **Properties** を右クリックします。

        3. 「**Internet Protocol Version 4 (TCP/IPv4)**」→「**Properties**」をクリックします。

        4. **IP アドレス**を `192.168.1.2` に手動で設定します。

            ![ipv4 properties](https://static.gl-inet.com/docs/kvm/faq/debrick/win7_set_ip.jpg){class="glboxshadow"}

        5. **Subnet mask** を `255.255.255.0`、**Default gateway** を `192.168.1.1` に設定します。

        6. **Preferred DNS server** は空欄のままでもかまいません。入力が必要な場合は、`192.168.1.1` または `8.8.8.8` を設定します。

        7. **OK** ボタンをクリックします。

    ??? "Windows 11"

        1. 設定を開きます。

        2. **ネットワークとインターネット**をクリックします。

        3. 「**Ethernet**」タブをクリックします。

            ![windows 11 ethernet](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet.png){class="glboxshadow"}

        4. [IP 割り当て] セクションで、**Edit** ボタンをクリックします。

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit1.png){class="glboxshadow"}

        5. **Manual** オプションを選択します。

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit2.png){class="glboxshadow"}

        6. **IPv4 toggle** スイッチをオンにします。

        7. 静的 **IP アドレス**を **192.168.1.2** に設定します。

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit3.png){class="glboxshadow"}

        8. **Subnet mask** を `255.255.255.0`、**Gateway** を `192.168.1.1` に設定します。

        9. **Preferred DNS** は空欄のままでもかまいません。入力が必要な場合は、`192.168.1.1` または `8.8.8.8` を設定します。

        10. 「**Save**」ボタンをクリックします。

    ??? "macOS"

        **注意：** 以下では macOS Big Sur 11 の画面を例に説明します。他のバージョンについては、[Apple Support](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"}でお使いの macOS のバージョンを選択してください。

        1. 画面の左上隅にある **Apple** アイコンをクリックし、**System Preferences** を選択します。

            ![macos system preferences](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences.png){class="glboxshadow"}

        2. 「**Network**」をクリックします。

            ![macos system preferences network](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences_network.png){class="glboxshadow"}

        3. 左側の **Ethernet** をクリックし、**Configure IPv4** の横にあるドロップダウン ボックスをクリックして、**Manually** を選択します。 USB イーサネット アダプターを使用している場合、イーサネットが見つからず、USB イーサネット アダプターの名前として表示される場合があります。

            ![macos ip manually](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_1.png){class="glboxshadow"}

        4. **IPv4 Address**～`192.168.1.2`、**Subnet Mask**～`255.255.255.0`、**Router**～`192.168.1.1`を入力し、右下の適用ボタンをクリックします。

            ![macos ip manually](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        以下では Ubuntu 24.04 LTS Desktop を例に説明します。

        1. **Settings** -> **Network** を開き、**Wired** 接続の横にある歯車アイコンをクリックします。

            ![IPv4](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_1.png){class="glboxshadow"}

        2. **IPv4** タブを選択し、**IPv4 Method** を **Manual** に設定します。**Addresses** の **Address** に `192.168.1.2`、**Netmask** に `255.255.255.0` を入力します。

            ![IPv4](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_2.png){class="glboxshadow"}

        3. **Apply** をクリックし、有線接続を一度オフにしてからオンに戻して変更を反映します。

5. ブラウザーで **http://192.168.1.1** にアクセスします。これは U-Boot Web UI です。

    ![Uboot web ui](https://static.gl-inet.com/docs/kvm/faq/debrick/uboot_ui.png){class="glboxshadow" width="700"}

    !!! Note

        - U-Boot の Web UI にアクセスできない場合は、コンピューター上で VPN やプロキシのソフトウェアが動作していないか確認してください。動作している場合は無効にします。

        - U-Boot のバージョンは製造日によって異なるため、上記の U-Boot Web UI は、表示されるものとまったく同じではない可能性があります。セキュリティ上の理由から、現在、個別の U-Boot アップグレードは提供されていません。

6. **Choose file** をクリックし、ファームウェア ファイルを選択します。次に、**Update firmware** ボタンをクリックします。

7. 3分ほど待ちます。 **更新中は KVM の電源を切らないでください。** ファームウェアの書き込みに成功すると、KVM は自動で再起動します。

8. 手順 4 で行ったコンピューターの IP 設定を元に戻します。

9. コンピューターと KVM の間のイーサネット ケーブルを取り外し、このイーサネット ケーブルまたは Wi-Fi を介して KVM をネットワーク ソース（ルーターやネットワーク スイッチなど）に接続します。

    KVM がインターネット アクセスを取得できるようになるまで、約 1 分間待ちます。これで、再び KVM にアクセスできるようになります。

    **注:** 通常、構成設定は保持されます。ただし、設定エラーにより回復が必要なシステム障害が発生した場合は、デフォルトに戻ります。

---

まだ質問がありますか？ [コミュニティ フォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} にアクセスしてください。

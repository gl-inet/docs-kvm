# Comet Q (GL-RMQ1) コンソール ガイド {#comet-q-gl-rmq1-console-guide}

**注記**：Comet Qの使用中に問題が発生した場合は、[Comet Qに関するよくある質問](faqs.md)で機能の制限やトラブルシューティング手順を確認してください。

---

## セッション {#session}

コンソールで、**Session**に移動します。設定ページには 4 つのセクションが含まれています。

- [ビデオ](#video)
- [音声](#audio)
- [キーボード](#keyboard)
- [マウス](#mouse)

### ビデオ {#video}

EDID、ビデオ品質、ビデオ送信、画面の向きなど、コンソールのビデオ設定をカスタマイズできます。

![video](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-video.png){class="glboxshadow"}

- **Type**: 被制御デバイスのタイプを選択します。

    システムは、推奨されるマウス モードと EDID 設定を自動的に適用して、最高のディスプレイ アスペクト比と制御精度を実現します。デバイスが正しく認識されない場合、またはカスタム タイプを使用する必要がある場合は、このオプションを切り替えます。

- **EDID**: Extended Display Identification Data の略で、最適な表示パラメータに自動的に一致します。

    デフォルト設定はほとんどのシナリオに適用され、通常は変更する必要はありません。詳細は[こちら](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}をご覧ください。 EDID 調整後に画面が更新されない場合は、被制御デバイスを再起動してください。

- **Transfer**: 映像の転送方式を WebRTC と Direct の間で切り替えます。WebRTC は滑らかな映像と安定した音声を提供します。Direct は低遅延でロスレスの映像を提供しますが、音声の転送には対応していません。

- **Quality**: ネットワーク環境と解像度の要件に応じて、ビデオ品質を低/中/高/超高/ロスレスに調整します。

- **Orientation**: コンソールの回転角度を 0°/90°/180°/270° に調整します。

- **View**: この設定は、ブラウザ ウィンドウのサイズを変更するときの画面のスケーリングを決定します。利用可能なオプション: アダプティブ、最高画質、オリジナル ピクセル。

### 音声 {#audio}

被制御デバイスの音声設定を調整できます。

![audio](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-audio.png){class="glboxshadow"}

- **Speaker**: 被制御デバイスからのオーディオ出力を制御します（システム サウンド、ビデオ オーディオなど）。

- **Microphone**: ローカル オーディオ（ユーザーの声など）を制御側デバイスからリモート エンドに送信します。ワンクリックのミュート、およびマイクをアクティブにするための長押しショートカット（つまり、Press To Speak）をサポートしています。

    **注**: 使用する前に、[Settings](#usb-devices) でショートカットを手動で設定する必要があります。

### キーボード {#keyboard}

**Keyboard** では、被制御デバイスで使用するキーボードの設定を行えます。

![keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-keyboard.png){class="glboxshadow"}

- **Bad Link Mode**: つまり、すぐにキーを放します。各キーの押下は 1 回の素早い押して放す動作として送信され、リモート制御中のキーの固着や意図しない繰り返し入力を防ぎます。

- **Show Virtual Keyboard**: コンソールに仮想キーボードを表示して使用します。

    ![show virtual keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-show-virtual-keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS**: この機能は、Cmd キーと Ctrl キーを交換して、さまざまなオペレーティング システム間でキーボードの互換性を確保します。

### マウス {#mouse}

マウスの設定を調整して、被制御デバイスのエクスペリエンスを向上させることができます。

![mouse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-mouse.png){class="glboxshadow"}

- **Show Local Cursor**: 現在のデバイスのマウスカーソルを画面上に表示します。

- **Mouse Jiggle**: マウス ジグル機能は、微妙な周期的なマウスの動きをシミュレートし、リモート会議やサーバー管理中など、長時間非アクティブな状態が続いて被制御デバイスがスリープ状態になるのを防ぎます。

- **Scroll Rate**: マウス ホイールのスクロール速度、またはホイール 1 回転ごとにスクロールされる行/単位数を指し、リモコン上でコンテンツが移動する速度に影響します。

- **Scroll Direction**: マウス ホイールを上下にスクロールすると、リモート画面上のコンテンツが同じ方向（自然スクロール）に移動するか、逆方向（従来のスクロール）に移動するかを決定します。

    標準、垂直反転、水平反転、両反転の 4 つの方向モードが利用可能です。

- **Mouse Mode**: 絶対モードと相対モードを切り替えて、さまざまなリモート コントロール シナリオでスムーズかつ正確なカーソル制御を保証します。

    !!! note "絶対モードと相対モードの違いは何ですか?"

        - **Relative Mode**: マウスの位置は、固定された画面座標ではなく動きに基づいて計算されます。マウスを制御するには、リモート ウィンドウ内をクリックする必要があります。カーソルがリモート画面内でロックされ、スムーズに移動できません。このモードでは、BIOS、古いシステム、および組み込みデバイスとの互換性が向上します。

        - **Absolute Mode**: マウスの位置は正確な画面座標に対応します。リモート カーソルはローカル カーソルをスムーズかつ正確に追従するため、ローカル画面とリモート画面の間でシームレスに移動できます。ネットワーク伝送により若干の遅延が発生する場合がありますが、日常のデスクトップ制御や正確な操作に最適です。

        要するに、毎日の制御をスムーズに行うには、Absolute を使用します。 BIOS アクセス、絶対位置をサポートしていない一部の古いデバイス、または誤ったカーソルの移動を避けるために相対を使用します。

- **Relative Sensitivity**: マウス モードが相対の場合に使用できます。

- **Primary Button**: 左右どちらのボタンを主ボタンとして使用するかを選択します。この機能は Comet Q のファームウェア v1.10.1 で導入されました。

## ツールボックス {#toolbox}

コンソールで、**Toolbox**に移動します。ツールボックス ページには、次の 5 つのセクションが含まれています。

- [クリップボード](#clipboard)
- [OCR](#ocr)
- [ショートカット](#shortcut)
- [ウェイク オン Lan](#wake-on-lan)
- [端末](#terminal)

### クリップボード {#clipboard}

クリップボードを使用すると、ファイルを転送することなく、制御側デバイスから被制御デバイスにテキストを簡単に貼り付けることができます。

![toolbox-clipboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-clipboard.png){class="glboxshadow"}

### OCR {#ocr}

OCR（光学文字認識）を使用すると、リモート画面上の領域を選択し、そこから簡単にテキストを抽出できます。この機能は Comet Q のファームウェア v1.10.1 で導入されました。

使用するには、下向き矢印をクリックし、中国語、英語、2 言語併用（Zh/En）など、希望する認識言語を選択します。

![recognition language](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-ocr.png){class="glboxshadow"}

次に、**Capture** をクリックすると、リモート画面が暗くなります。抽出したいテキストの周りにボックスを描くと、システムが自動的にそれを識別します。必要に応じて、認識されたテキストをコピーできます。

![copy text](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/ocr-copy-text.png){class="glboxshadow"}

この機能を使用すると、リモート画面（つまり、被制御デバイス）からテキストを簡単にキャプチャし、それをローカル制御側デバイスにコピーできます。

### ショートカット {#shortcut}

ショートカットを使用すると、仮想キーボードを使用せずにアクションをより速く実行できるため、より効率的に作業し、日常業務の時間を節約できます。ここでいくつかの一般的なショートカットを見つけることができます。

![toolbox-shortcut1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut1.png){class="glboxshadow"}

**Modify** をクリックして、必要に応じてショートカット オプションを調整します。

![toolbox-shortcut2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut2.png){class="glboxshadow"}

### ウェイク オン ラン {#wake-on-lan}

Wake-on-LAN (WOL) は、被制御デバイスの電源をリモートでオンにしたり、低電力状態から復帰したりできるようにするテクノロジーです。

**Add Device** をクリックし、同じ LAN からデバイスを選択します。

![toolbox-wol](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-wake-on-lan.png){class="glboxshadow"}

![wol-add-device](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-device.png){class="glboxshadow" width=500}

追加したいデバイスがリストにない場合は、**Add Manually** をクリックし、デバイス名と MAC アドレスを入力します。

![wol-add-manually](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-manually.png){class="glboxshadow" width=500}

### ターミナル {#terminal}

Comet Q の端末にアクセスして、詳細な設定を行うことができます。 「**Access**」をクリックします。

![toolbox-terminal1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal1.png){class="glboxshadow"}

GLKVM ターミナルにリダイレクトされます。

![toolbox-terminal2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal2.png){class="glboxshadow"}

## 仮想メディア {#virtual-media}

コンソールで、**Virtual Media**に移動します。 Comet Q は、読み取り/書き込み USB ドライブをエミュレートできるため、制御側デバイスと制御側デバイスの間でファイルを共有および管理できます。

![virtual media](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/virtual-media.png){class="glboxshadow"}

### ファイル共有 {#file-sharing}

**制御側デバイスから被制御デバイスにファイルを共有するには、以下の手順に従ってください。**

1. ボックスをドラッグまたはクリックして、制御側デバイスからファイルをアップロードするか、URL からアップロードします。

    アップロードされると、以下のようにファイルが表示されます。

    ![file-sharing1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing1.png){class="glboxshadow"}

2. 「**Mount To Remote**」→「**File Sharing**」をクリックします。

    ![file-sharing2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing2.png){class="glboxshadow"}

3. A ウィンドウがコンソールにポップアップ表示され、ファイル共有の手順が示されます。

    ![file-sharing3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing3.png){class="glboxshadow"}

4. 少し待つと、**"GLKVM"** という名前のドライブが画面に自動的に表示されます。以前に制御側デバイスから Comet Q にアップロードしたファイルが、制御側デバイスに共有されていることがわかります。これで、被制御デバイス上のこのドライブ内のファイルを表示、移動、または削除できるようになります。

    ![file-sharing4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing4.png){class="glboxshadow"}

    **Tips**: ドライブが自動的にポップアップしない場合は、被制御デバイスの **This PC** に移動します。

    ![this pc](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/thispc.png){class="glboxshadow"}

    次に、**GLKVM** という名前のドライブを見つけます。これで、このドライブ内のファイルを表示、移動、または削除できるようになります。

5. 共有を停止する場合は、ツールバーの **Virtual Media** をクリックし、**Stop Sharing** をクリックします。

    ![stop sharing1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing1.png){class="glboxshadow"}

**被制御デバイスから制御側デバイスにファイルを共有するには、以下の手順に従ってください。**

1. 被制御デバイスで、共有するファイルをドライブ **GLKVM** に移動またはコピーします。

    たとえば、「gl-rm10_datasheet」という名前の PDF ファイルが、被制御デバイスのデスクトップからドライブ **GLKVM** に移動されました。

    ![file-sharing5](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing5.png){class="glboxshadow"}

2. Comet Q のコンソールに移動し、ツールバーの **Virtual Media** をクリックして、**Stop Sharing** をクリックします。

    ![stop sharing2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing2.png){class="glboxshadow"}

3. このファイルは、次に示すように、**Virtual Media** の下に表示されます。これで、このファイルを Comet Q から制御側デバイスにダウンロードできるようになります。

    ![file sharing6](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing6.png){class="glboxshadow"}

### ディスクをフォーマットします {#format-disk}

ワンクリックでディスクをフォーマットしたり、仮想メディアを無効にしたりできます。

![format disk](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/format-disable.png){class="glboxshadow"}

- **Format**: ディスク上のすべてのデータを消去し、ファイル システム構造を再初期化します。

- **Disable**: 仮想メディアを無効にすると、KVM デバイスがすぐに再起動されます。

## アプリ センター {#apps-center}

コンソールで、**Apps Center**に移動します。統合されたアプリケーションはここにあります。

![apps center](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"} は、ポート転送や複雑なファイアウォールの設定を行わずに、デバイス間で暗号化されたピアツーピア プライベート ネットワークを構築する WireGuard ベースのメッシュ VPN サービスです。

Comet Q は Tailscale と統合され、Tailscale 仮想ネットワーク経由でリモート アクセスできるようになります。

Comet Q と制御側デバイスを同じ Tailscale アカウントにバインドするだけで、GLKVM アプリをインストールしなくても、制御側デバイスの Web ブラウザーに **Tailscale 仮想 IP** を入力することで、Comet Q にリモート アクセスできます。詳細は[こちら](../../faq/remote_access_via_tailscale.md){target="_blank"}をご参照ください。

バインド後、コンソールにはリンクされた Tailscale アカウントが表示され、出口ノードやサブネット ルートなどの高度な機能のロックが解除されます。

![tailscale enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-tailscale-enabled.png){class="glboxshadow" width=430}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"} は、暗号化されたオーバーレイ仮想ネットワークを作成し、分散したデバイスをあたかも同じローカル エリア ネットワーク内にあるかのようにグローバルに接続します。

Comet Q は ZeroTier と統合されており、ZeroTier 仮想ネットワーク経由でリモート アクセスできるようになります。

Comet Q と制御側デバイスを同じ ZeroTier ネットワークに参加させるだけで、GLKVM アプリをインストールしなくても、制御側デバイスの Web ブラウザーに **ZeroTier IP** を入力することで、Comet Q にリモート アクセスできます。詳細は[こちら](../../faq/remote_access_via_zerotier.md){target="_blank"}をご参照ください。

バインド後、コンソールには ZeroTier ネットワーク ID と仮想 IP が表示されます。

![zerotier enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-zerotier-enabled.png){class="glboxshadow" width=430}

### NetBird {#netbird}

[NetBird](https://netbird.io/){target="_blank"} は、家庭用およびビジネス用の安全なプライベート ネットワークを構築できるオープンソースのゼロトラスト ネットワーキング プラットフォームです。 WireGuard® ベースのオーバーレイ ネットワークとして、NetBird は、いつでもどこでもデバイスへの安全なアクセスを可能にします。

Comet Q は NetBird と統合されており、NetBird 仮想ネットワークを介してリモートアクセスできます。この機能は Comet Q のファームウェア v1.10.1 で導入されました。

Comet Q と制御側デバイスを同じ NetBird アカウントにバインドするだけで、GLKVM アプリをインストールしなくても、制御側デバイスの Web ブラウザーに **NetBird 仮想 IP** を入力することで、Comet Q にリモート アクセスできます。詳細は[こちら](../../faq/remote_access_via_netbird.md){target="_blank"}をご参照ください。

バインド後、コンソールには NetBird 仮想 IP が表示されます。

![netbird enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-netbird-enabled.png){class="glboxshadow" width=430}

## ヘルプ {#help}

コンソールで、**Help**に移動します。ここでは、GL.iNet KVM に関する詳細情報とヘルプ ドキュメント、およびトラブルシューティング用のログをエクスポートできます。

![help](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/help.png){class="glboxshadow"}

## ツールバー {#toolbar}

コンソールで、右上隅に移動して次のツールにアクセスします。

- [ツールバーを折りたたむ](#collapse)
- [フルスクリーン](#fullscreen)
- [アップグレード](#upgrade)
- [接続統計](#connection-stats)
- [クラウドサービス](#cloud-service)
- [ログアウト](#logout)

### 折りたたむ {#collapse}

右上隅の上向き矢印アイコンをクリックして、ツールバーを折りたたみます。

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse1.png){class="glboxshadow"}

ツールバーが折りたたまれている場合、上部の下向き矢印アイコンをクリックして展開します。

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse2.png){class="glboxshadow"}

### フルスクリーン {#fullscreen}

右上隅の全画面アイコン（四角形）をクリックして、全画面モードに切り替えます。

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen1.png){class="glboxshadow"}

全画面表示を終了するには、**Esc** キーを押し続けるか、右上隅にある全画面表示を終了するアイコン（格子状）をクリックします。

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen2.png){class="glboxshadow"}

### アップグレード {#upgrade}

右上隅にあるファームウェアのバージョンをクリックして、アップデートを確認します。

![firmware upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade1.png){class="glboxshadow"}

新しいファームウェアが利用可能な場合は、ポップアップ ウィンドウでオンライン アップグレードを実行できます。または、[ファームウェア ダウンロード センター](https://dl.gl-inet.com/kvm){target="_blank"} から最新のファームウェアをダウンロードし、必要に応じてローカル アップグレードを実行します。

![firmware upgrade 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade2.png){class="glboxshadow" width=434}

### 接続統計 {#connection-stats}

接続統計には、遅延、ジッター、その他のリアルタイム メトリックを監視するデータ ダッシュボードが含まれています。

リスト アイコンをクリックして、デバイスのステータスとリアルタイム データを表示します。

![data dashboard 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_1.png){class="glboxshadow"}

グラフ アイコンをクリックすると、ネットワーク遅延、ネットワーク ジッター、パケット損失率、リアルタイム フレーム レート、再生遅延などの統計データが表示されます。

![data dashboard 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_2.png){class="glboxshadow"}

### クラウド サービス {#cloud-service}

GL.iNet KVM クラウドを使用すると、制御対象のデバイスにリモートからアクセスできます。詳細は[こちら](../../faq/remote_access_via_cloud.md){target="_blank"}をご参照ください。

Comet Q がクラウドにバインドされると、コンソールには次のようにクラウドのステータスが表示されます。

![cloud service](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/cloud.png){class="glboxshadow"}

### ログアウト {#logout}

ログアウトするには、Logout アイコンをクリックします。

![layout](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/logout.png){class="glboxshadow"}

## 設定 {#settings}

コンソールで、ナビゲーション バーの [設定] アイコンをクリックして、次の [設定] ページを開きます。この機能はファームウェア v1.10.1 で導入されました。

- [USB デバイス](#usb-devices)
- [基本設定](#preferences)
- [ネットワーク](#network)
- [セキュリティ](#security)
- [クラウド](#cloud)
- [システム](#system)

![Settings](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings.png){class="glboxshadow"}

### USB デバイス {#usb-devices}

**USB Devices** では、エミュレートされたすべての USB デバイスを一元管理できます。このページで仮想周辺機器を有効または無効にして、被制御ホストとの互換性を高められます。

![USB Emulated Devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-usb-devices.png){class="glboxshadow"}

- **Microphone**

    マイクがミュートになっているときに Settings をクリックすると、使い方に合わせてショートカットを設定できます。割り当てたショートカットキーを押している間はマイクが有効になり、キーを放すと再びミュートになります。

    ![mic settings 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-1.png){class="glboxshadow" width=600}

    ![mic settings 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-2.png){class="glboxshadow" width=434}

- **Device Identity**

    被制御デバイスによって認識される KVM の ID をカスタマイズまたは変更します。 EDID とデバイス ID は同期されたままであることに注意してください。どちらかを変更すると、もう一方も自動的に更新され、デバイスが正しく認識されるようになります。

    ![device Identity](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/device-identity.png){class="glboxshadow" width=350}

### 基本設定 {#preferences}

基本設定では、レイアウト基本設定、システム設定、およびデバイス画面設定を管理できます。

![Preferences](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings_preferences.png){class="glboxshadow"}

- **Layout Preferences**:必要に応じて、全画面でツールバーを表示したり、ウィンドウ モードでステータス バーを表示したりすることを管理できます。

- **System Settings**: ブラウザーのタブタイトル（Tab Title）、言語（Language：中国語、英語、または日本語）、カラーモード（Color Mode：Light または Dark）、地域に合ったタイムゾーン（Timezone）を選択します。

- **Device Screen**: デバイス画面を管理し、プレビューできます。設定できる項目は Time Format と Wallpaper です。

### ネットワーク {#network}

Comet Q のホスト名や IP アドレスなどのネットワークの詳細を確認および変更できます。

![network](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-network.png){class="glboxshadow"}

- **Hostname**: デバイスのホスト名はコンソールで直接変更できます。

- **Wireless**: Comet Q が Wi-Fi ネットワークに接続すると、その IP アドレス、ゲートウェイ、および MAC アドレスがここに表示されます。

    別の Wi-Fi ネットワークに接続するには、**Switch Network** をクリックして利用可能なネットワークの一覧から選択するか、**Join other network** をクリックしてネットワークの詳細を手動で入力します。

    ![join wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-1.png){class="glboxshadow" width=500}

    **Preset Wi-Fi** を使用してネットワークを事前に保存することもできます。SSID を入力し、セキュリティの種類を選択して、必要に応じてパスワードを入力し、**Save** をクリックします。

    **注**: 事前設定できるネットワークは 1 つだけです。デバイスが事前設定された Wi-Fi を検出すると、優先的に接続します。

    ![preset wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-2.png){class="glboxshadow" width=500}

### セキュリティ {#security}

セキュリティにより、管理者パスワードの変更、2 要素認証の有効化、TLS 証明書のカスタマイズが可能になります。

![security](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-security.png){class="glboxshadow"}

- 管理者パスワードの変更

    ![change admin password](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/change-password.png){class="glboxshadow" width="434"}

- 2FA: アカウントを保護するために 2 要素認証を有効にします。

    ![2FA](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/2fa.png){class="glboxshadow" width="434"}

- TLS 証明書

    ブラウザーからのアクセスには、プリインストールされたデフォルトの証明書が使用されます。独自の TLS 証明書を使用するには、TLS Certificate の **Custom** をクリックし、**証明書ファイルと秘密鍵ファイル**をアップロードします。

    ![TLS certificate custom](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/tls-certificate.png){class="glboxshadow" width=650}

### クラウド {#cloud}

クラウドを使用すると、クラウド サービスを通じてデバイスにリモートでアクセスし、管理できます。

URL を使用してデバイスを直接クラウドにバインドできます。**More Settings** には Bind With Code と Download App があり、必要に応じて Disable も使用できます。

![Cloud 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-1.png){class="glboxshadow"}

正常にバインドされると、バインドされたクラウド アカウント情報を表示できます。 **Access Cloud** をクリックしてデバイスを管理するか、**More Settings** をクリックして必要に応じて無効にするかバインドを解除します。

![Cloud 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-2.png){class="glboxshadow"}

または、上部のツールバーにあるクラウド サービスを介して上記の管理操作を実行することもできます。

### システム {#system}

システム設定では、次の設定を行うことができます。

![system](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-system.png){class="glboxshadow"}

- **System**: **Reboot** をクリックしてデバイスを再起動するか、**Reset** をクリックして現在のデバイス構成をクリアし、デバイスを再度セットアップします。

- **Upgrade**: Beta Center を有効にしてベータ版ファームウェアの更新を受け取るか、Local Upgrade を使用してローカルファイルから手動でインストールできます。

    ![local Upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setthing_system_local_upgrade.png){class="glboxshadow" width=434}

- **Help & Support**: Export Log Files では、トラブルシューティングやアフターサポート用にデバイスの動作ログを保存できます。Help Document では、ユーザーガイド、FAQ、トラブルシューティングのドキュメントにアクセスできます。

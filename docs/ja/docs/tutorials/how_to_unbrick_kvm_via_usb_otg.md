# USB OTG 経由で KVM を解除する方法 {#how-to-unbrick-kvm-via-usb-otg}

このチュートリアルでは、USB OTG を使用して GL.iNet KVM デバイスのブリックを解除する方法について説明します。この方法は、KVM デバイスがブリックされており、標準のファームウェア アップデートまたは U-Boot セーフ モードでは復元できない状況に適しています。

**注記:** この方法は GL-RMQ1（Comet Q）専用です。他の KVM モデルは U-Boot で復旧してください。詳しくは [U-Boot で KVM を復旧する方法](../faq/how_to_unbrick_kvm_via_u-boot.md)を参照してください。

## 対応モデル {#supported-models}

!!! note "対応モデル"
    2. GL-RMQ1 (Comet Q)

!!! note "非対応モデル"
    2. GL-RM1 (Comet)
    2. GL-RM1PE (Comet PoE)
    2. GL-RM10 (Comet Pro)
    2. GL-RM10RC (Comet 5G)
    2. GL-RM4PE (Comet X)

## 準備 {#preparation}

デバイスのブロックを解除するには、次のツールを準備してください。

- Windows、macOS、または Ubuntu を搭載し、データ転送に対応する USB-C ポートがあるコンピューター。
- ピン（Reset の穴に差し込むため）

**注記**:

- GL-RMQ1 の内蔵 USB-C ケーブルを電源アダプターに接続しないでください。

- ファームウェアを書き込む前に `factory` パーティションをバックアップし、MAC アドレスや証明書などのデバイス固有のデータを保存します。Web UI にアクセスできる場合は、**Toolbox** -> **Terminal** に移動し、**Access** をクリックして次のコマンドを実行します。

      ```
      dd if=/dev/mtd6 of=/userdata/media/factory.bin
      ```

      バックアップ ファイルは **Virtual Media** に表示され、ローカル コンピューターにダウンロードできます。

- リカバリ プロセス中に、GL-RMQ1 とコンピューターの間の USB-C ケーブルを取り外さないでください。そうしないと、デバイスが損傷する可能性があります。

## 復旧手順 {#unbrick-steps}

### Windows {#windows}

1. GL-RMQ1 デバイスの U-Boot ファームウェアを[こちら](https://dl.gl-inet.com/kvm/rmq1/stable)からコンピューターにダウンロードします（**DOWNLOAD FOR USB OTG** を選択してください）。

      ![rmq1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/rmq1-usbotg.png){class="glboxshadow"}

2. USB ドライバーをインストールします。

      1. [ここ](https://fw.gl-inet.com/tools/ax/Driver_V1.20.46.1.7z) からドライバー パッケージをコンピューターにダウンロードし、任意のディレクトリに解凍します。

      2. `DriverSetup.exe` ファイルをダブルクリックしてインストーラーを実行します。

         ![driver-1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-1.png){class="glboxshadow"}

         ![driver-2](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-2.png){class="glboxshadow"}

         ![driver-3](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-3.png){class="glboxshadow"}

3. AXDL ツールをインストールします。

      1. [ここ](https://fw.gl-inet.com/tools/ax/AXDL_V1.24.22.1.7z) から AXDL をコンピュータにダウンロードし、簡単にアクセスできるディレクトリに解凍します。

      2. `AXDL.exe` ファイルをダブルクリックして、フラッシュ ツールを実行します。

         ![axdl-1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-1.png){class="glboxshadow"}

4. 任意の手順です。書き込み後に自動で再起動するには、AXDL で **Settings** -> **Options** を開き、**Reboot to normal after download** を有効にして **OK** をクリックします。この設定が無効の場合は、書き込み完了後に電源ケーブルを抜き差しして手動で再起動します。

      ![AXDL](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/enable_reboot.png){class="glboxshadow"}

5. AXDL パネルを開き、`load.axp` をクリックし、手順 1 でダウンロードしたファームウェアを選択してアップロードします。

      ![axdl-2](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-2.png){class="glboxshadow"}

      「`Start downloading`」をクリックします。

      ![axdl-3](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-3.png){class="glboxshadow"}

6. GL-RMQ1 の電源を切ります。底面の RESET の穴にピンを差し込み、**ボタンを押したまま付属の USB-C ケーブルで GL-RMQ1 をコンピューターに接続します**。

      ステータス列に `Downloading...` が表示されたら、RESET ボタンを放します。

      ![axdl-4](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-4.png){class="glboxshadow"}

7. AXDL ツールに `Passed` が表示されるまで待って、フラッシュ プロセスが完了したことを確認します。

      ![axdl-5](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-5.png){class="glboxshadow"}

### macOS / Linux {#macos-linux}

公式 AXDL ツールは Windows のみです。 macOS および Linux の場合は、Rust で書かれたオープンソースの非公式 Axera イメージ ダウンローダーである axdl-rs を使用できます。

1. [rustup](https://rustup.rs/) 経由で Rust ツールチェーンをインストールします

2. GL-RMQ1 デバイスの U-Boot ファームウェアを[こちら](https://dl.gl-inet.com/kvm/rmq1/stable)からコンピューターにダウンロードします（**DOWNLOAD FOR USB OTG** を選択してください）。

      ![rmq1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/rmq1-usbotg.png){class="glboxshadow"}

3. ソースリポジトリをクローンし、そのディレクトリに移動します。この手順は macOS と Linux の両方で必要です。Git がインストールされていることを確認し、次のコマンドを実行してください。

      ```bash
      git clone https://github.com/gl-inet/axdl-rs.git
      cd axdl-rs
      ```

      以降のコマンドは、このディレクトリ内で実行してください。

4. プラットフォーム固有の依存関係をインストールします。

      - **Linux (Debian ベース)**

         ```
         sudo apt install -y libudev-dev libusb-1.0-0-dev
         ```
         通常のユーザーがデバイスにアクセスできるように udev ルールを構成します。

         ```
         # Copy the udev rule file to the system directory
         sudo cp 99-axdl.rules /etc/udev/rules.d/

         # Reload udev rules to apply changes
         sudo udevadm control --reload
         ```

         ユーザーが `plugdev` グループに属していない場合は、そのユーザーをグループに追加し、変更を有効にするために再ログインしてください。

         ```
         sudo usermod -a -G plugdev $USER
         ```

      - **macOS**

         `brew` 経由で `libusb` をインストールし、USB と KVM デバイスとの通信を有効にします。

         ```
         brew install libusb
         ```

5. どちらのプラットフォームでも、`axdl-cli` ツールをビルドします。

      ```bash
      cargo build --bin axdl-cli --package axdl-cli
      ```

6. 次のコマンドを入力してファームウェアをフラッシュします。 ` /path/to/firmware.axp ` を、ダウンロードしたファームウェア ファイルへの実際のパスに置き換えてください。

      ```
      cargo run --bin axdl-cli --package axdl-cli -- --file /path/to/firmware.axp --wait-for-device
      ```

      ツールは `Waiting for device to be ready` を表示し、待機状態になります。

7. GL-RMQ1 の電源を切ります。底面の RESET の穴にピンを差し込み、**ボタンを押したまま付属の USB-C ケーブルで GL-RMQ1 をコンピューターに接続します**。

8. フラッシュプロセスが完了するまで待ちます。

      書き込みが完了すると、ターミナルに以下のような出力が表示されます。コンパイラーの警告は無視して構いません。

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

      書き込み後に GL-RMQ1 が自動で再起動しない場合は、電源を入れ直して新しいファームウェアで起動します。

---

まだ質問がありますか？ [コミュニティ フォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} にアクセスしてください。

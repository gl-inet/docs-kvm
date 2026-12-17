# USB OTG를 사용해 KVM의 작동 불능 상태를 복구하는 방법 {#how-to-unbrick-kvm-via-usb-otg}

이 튜토리얼에서는 USB OTG를 사용해 GL.iNet KVM 장치의 작동 불능 상태를 복구하는 방법을 설명합니다. KVM 장치가 작동하지 않고 일반 펌웨어 업데이트나 U-Boot 안전 모드로 복구할 수 없을 때 사용하세요.

**참고:** 이 방법은 GL-RMQ1 (Comet Q)에만 적용됩니다. 다른 KVM 모델은 U-Boot를 사용해 복구하세요. [U-Boot를 사용해 KVM의 작동 불능 상태를 복구하는 방법](../faq/how_to_unbrick_kvm_via_u-boot.md)을 참조하세요.

## 지원 모델 {#supported-models}

!!! note "지원 모델"
    - GL-RMQ1 (Comet Q)

!!! note "지원되지 않는 모델"
    - GL-RM1 (Comet)
    - GL-RM1PE (Comet PoE)
    - GL-RM10 (Comet Pro)
    - GL-RM10RC (Comet 5G)
    - GL-RM4PE (Comet X)

## 준비 {#preparation}

복구에 필요한 다음 장비를 준비하세요.

- 데이터 전송을 지원하는 USB-C 포트가 있는 Windows, macOS 또는 Ubuntu 컴퓨터
- Reset 핀홀에 넣을 핀

**참고**:

- GL-RMQ1의 내장 USB-C 케이블을 전원 어댑터에 연결하지 마세요.

- 펌웨어를 플래싱하기 전에 MAC 주소와 인증서 등 장치별 데이터를 보존할 수 있도록 `factory` 파티션을 백업하세요. 웹 UI에 계속 액세스할 수 있다면 **Toolbox** -> **Terminal**로 이동하고 **Access**를 클릭하고 아래 명령을 실행하세요:

      ```
      dd if=/dev/mtd6 of=/userdata/media/factory.bin
      ```

      백업 파일이 **Virtual Media**에 표시되며, 로컬 컴퓨터에 다운로드할 수 있습니다.

- 복구 중에는 GL-RMQ1과 컴퓨터를 연결하는 USB-C 케이블을 분리하지 마세요. 장치가 손상될 수 있습니다.

## 복구 단계 {#unbrick-steps}

### Windows {#windows}

1. [여기](https://dl.gl-inet.com/kvm/rmq1/stable)에서 GL-RMQ1용 USB OTG 펌웨어를 컴퓨터에 다운로드하세요.

      ![rmq1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/rmq1-usbotg.png){class="glboxshadow"}

2. USB 드라이버를 설치하세요:

      1. [여기](https://fw.gl-inet.com/tools/ax/Driver_V1.20.46.1.7z)에서 드라이버 패키지를 컴퓨터에 다운로드하고 원하는 디렉터리에 압축을 푸세요.

      2. `DriverSetup.exe` 파일을 두 번 클릭하여 설치 프로그램을 실행하세요.

         ![driver-1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-1.png){class="glboxshadow"}

         ![driver-2](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-2.png){class="glboxshadow"}

         ![driver-3](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/driver-3.png){class="glboxshadow"}

3. AXDL 도구를 설치하세요.

      1. [여기](https://fw.gl-inet.com/tools/ax/AXDL_V1.24.22.1.7z)에서 AXDL을 컴퓨터에 다운로드하고 쉽게 찾을 수 있는 디렉터리에 압축을 푸세요.

      2. `AXDL.exe` 파일을 두 번 클릭하여 플래싱 도구를 실행하세요.

         ![axdl-1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-1.png){class="glboxshadow"}

4. (선택 사항) 플래싱 후 장치를 자동으로 재부팅하려면 AXDL 창을 열고 **Settings** -> **Options**로 이동하세요. **Reboot to normal after download**를 활성화하고 **OK**를 클릭하세요. 이 옵션을 활성화하지 않으면 플래싱 완료 후 전원 케이블을 뽑았다가 다시 연결하여 장치를 수동으로 재부팅해야 합니다.

      ![enable reboot](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/enable_reboot.png){class="glboxshadow"}

5. AXDL 창에서 `load.axp`를 클릭한 다음 1단계에서 다운로드한 펌웨어를 선택해 업로드하세요.

      ![axdl-2](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-2.png){class="glboxshadow"}

      `Start downloading`을 클릭하세요.

      ![axdl-3](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-3.png){class="glboxshadow"}

6. GL-RMQ1의 전원을 끄세요. 장치 밑면의 RESET 핀홀에 핀을 넣고 **버튼을 누른 상태에서 동봉된 USB-C 케이블로 GL-RMQ1을 컴퓨터에 연결하세요**.

      Status 열에 `Downloading...`이 표시되면 RESET 버튼에서 손을 떼세요.

      ![axdl-4](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-4.png){class="glboxshadow"}

7. 플래싱 완료를 확인할 수 있도록 AXDL 도구에 `Passed`가 표시될 때까지 기다리세요.

      ![axdl-5](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/axdl-5.png){class="glboxshadow"}

### macOS / Linux {#macos-linux}

공식 AXDL 도구는 Windows에서만 사용할 수 있습니다. macOS와 Linux에서는 Rust로 작성된 오픈 소스 비공식 Axera 이미지 다운로드 도구인 axdl-rs를 사용할 수 있습니다.

1. [rustup](https://rustup.rs/)을 사용해 Rust 툴체인을 설치하세요.

2. [여기](https://dl.gl-inet.com/kvm/rmq1/stable)에서 GL-RMQ1용 USB OTG 펌웨어를 컴퓨터에 다운로드하세요.

      ![rmq1](https://static.gl-inet.com/docs/kvm/tutorials/how_to_unbrick_kvm_via_usb_otg/rmq1-usbotg.png){class="glboxshadow"}

3. 소스 저장소를 복제하고 해당 디렉터리로 이동하세요. 이 단계는 macOS와 Linux 모두에서 필요합니다. Git이 설치되어 있는지 확인한 후 아래 명령을 실행하세요:

      ```bash
      git clone https://github.com/gl-inet/axdl-rs.git
      cd axdl-rs
      ```

      나머지 명령은 이 디렉터리에서 실행하세요.

4. 플랫폼별 종속 패키지를 설치하세요:

      - **Linux (Debian 기반)**

         ```
         sudo apt install -y libudev-dev libusb-1.0-0-dev
         ```
         일반 사용자도 장치에 액세스할 수 있도록 udev 규칙을 설정하세요:

         ```
         # Copy the udev rule file to the system directory
         sudo cp 99-axdl.rules /etc/udev/rules.d/

         # Reload udev rules to apply changes
         sudo udevadm control --reload
         ```

         사용자가 `plugdev` 그룹에 속해 있지 않으면 해당 그룹에 추가한 다음, 변경 사항이 적용되도록 다시 로그인하세요.

         ```
         sudo usermod -a -G plugdev $USER
         ```

      - **macOS**

         KVM 장치와 USB로 통신할 수 있도록 `brew`를 사용해 `libusb`를 설치하세요:

         ```
         brew install libusb
         ```

5. 두 플랫폼 모두 다음 명령으로 `axdl-cli` 도구를 빌드하세요:

      ```bash
      cargo build --bin axdl-cli --package axdl-cli
      ```

6. 다음 명령을 입력해 펌웨어를 플래싱하세요. ` /path/to/firmware.axp `를 다운로드한 펌웨어 파일의 실제 경로로 바꾸세요.

      ```
      cargo run --bin axdl-cli --package axdl-cli -- --file /path/to/firmware.axp --wait-for-device
      ```

      도구에 `Waiting for device to be ready`가 표시되고 대기 상태가 됩니다.

7. GL-RMQ1의 전원을 끄세요. 장치 밑면의 RESET 핀홀에 핀을 넣고 **버튼을 누른 상태에서 동봉된 USB-C 케이블로 GL-RMQ1을 컴퓨터에 연결하세요**.

8. 플래싱이 끝날 때까지 기다리세요.

      플래싱이 끝나면 터미널에 다음과 비슷한 출력이 표시됩니다. 컴파일러 경고는 무시해도 됩니다.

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

      플래싱 후 장치가 자동으로 재부팅되지 않을 수 있습니다. 이 경우 새 펌웨어로 부팅되도록 GL-RMQ1의 전원을 껐다가 다시 켜세요.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

# RKDevTool을 사용해 KVM의 작동 불능 상태를 복구하는 방법 {#how-to-unbrick-kvm-via-rkdevtool}

이 튜토리얼에서는 RKDevTool을 사용해 GL.iNet KVM의 작동 불능 상태를 복구하는 방법을 설명합니다. KVM이 작동하지 않고 일반 펌웨어 업데이트나 U-Boot 안전 복구 모드로 복구할 수 없을 때 사용하세요.

**참고:** GL-RMQ1 (Comet Q)은 RKDevTool을 통한 펌웨어 플래싱을 지원하지 않습니다. USB OTG를 사용해 복구하세요. [USB OTG를 사용해 KVM의 작동 불능 상태를 복구하는 방법](how_to_unbrick_kvm_via_usb_otg.md)을 참조하세요.

## 지원 모델 {#supported-models}

!!! note "지원 모델"
    - GL-RM1 (Comet)
    - GL-RM1PE (Comet PoE)
    - GL-RM10 (Comet Pro)
    - GL-RM10RC (Comet 5G)
    - GL-RM4PE (Comet X)

!!! note "지원되지 않는 모델"
    - GL-RMQ1 (Comet Q)

## 준비 {#preparation}

복구에 필요한 다음 장비를 준비하세요.

- Windows 컴퓨터
- USB 데이터 케이블
- 전원 어댑터(KVM 장치용)

!!! Note

    복구 중에는 USB 케이블을 분리하거나 KVM의 전원을 끄지 마세요. 장치가 손상될 수 있습니다.

    복구를 시작하기 전에 중요한 데이터를 백업하는 것이 좋습니다.

## 복구 단계 {#unbrick-steps}

복구가 실패하지 않도록 다음 단계를 순서대로 진행하세요.

1. KVM 장치의 전원을 끄세요.

2. [여기](https://dl.gl-inet.com/kvm){target="_blank"}에서 사용 중인 KVM 장치의 최신 펌웨어를 컴퓨터에 다운로드하세요.

3. [여기](https://static.gl-inet.com/docs/kvm/tutorials/debrick_via_rkdriver/DriverAssitant_v5.11.zip)에서 드라이버 패키지를 컴퓨터에 다운로드하고 원하는 디렉터리에 압축을 푸세요.

4. .exe 파일을 두 번 클릭하여 드라이버 설치를 완료하세요.

    ![install driver](https://static.gl-inet.com/docs/kvm/tutorials/debrick_via_rkdriver/install_driver_1.png){class="glboxshadow"}

    ![install driver](https://static.gl-inet.com/docs/kvm/tutorials/debrick_via_rkdriver/install_driver_2.png){class="glboxshadow"}

5. [여기](https://static.gl-inet.com/docs/kvm/tutorials/debrick_via_rkdriver/RKDevTool_Release_v3.37.zip)에서 **RKDevTool**을 컴퓨터에 다운로드하고 쉽게 찾을 수 있는 디렉터리에 압축을 푸세요.

6. .exe 파일을 두 번 클릭하여 컴퓨터에서 플래싱 도구를 실행하세요.

    ![run rkdevtool](https://static.gl-inet.com/docs/kvm/tutorials/debrick_via_rkdriver/run_rkdevtool_1.png){class="glboxshadow"}

    ![run rkdevtool](https://static.gl-inet.com/docs/kvm/tutorials/debrick_via_rkdriver/run_rkdevtool_2.png){class="glboxshadow"}

7. USB 데이터 케이블로 KVM의 Type-C OTG 포트를 컴퓨터의 USB 포트에 연결하세요.

    아래 그림은 Comet (GL-RM1)의 Type-C OTG 포트 위치를 보여 줍니다.

    ![connect usb cable](https://static.gl-inet.com/docs/kvm/tutorials/debrick_via_rkdriver/otg-port-rm1.png){class="glboxshadow gl-60-desktop"}

8. RESET 버튼을 누른 상태에서 KVM에 전원 케이블을 꽂고 버튼을 **10초** 동안 누르세요. 그런 다음 버튼에서 손을 떼면 KVM 장치가 Loader 모드로 진입합니다.

    ![reset button](https://static.gl-inet.com/docs/kvm/tutorials/debrick_via_rkdriver/reset_button_rm1.jpg){class="glboxshadow" width="433"}

9. RKDevTool 창에서 **Upgrade Firmware** -> **Firmware**로 이동한 다음, 2단계에서 다운로드한 펌웨어를 선택해 업로드하세요.

    ![select firmware](https://static.gl-inet.com/docs/kvm/tutorials/debrick_via_rkdriver/select_firmware.png){class="glboxshadow"}

    그런 다음 Firmware 탭 옆의 **Upgrade** 탭으로 이동하세요. "Found Loader Device"가 표시되고 펌웨어 플래싱이 시작됩니다.

    ![rkdevtool panel](https://static.gl-inet.com/docs/kvm/tutorials/debrick_via_rkdriver/rkdevtool_panel.jpg){class="glboxshadow"}

    업그레이드가 완료되면 KVM 장치가 자동으로 재시작됩니다.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
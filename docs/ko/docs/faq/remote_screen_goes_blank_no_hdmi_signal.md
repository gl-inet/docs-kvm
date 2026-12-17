# 원격 화면이 공백으로 표시되거나 HDMI 신호가 표시되지 않으면 어떻게 해야 합니까? {#what-should-i-do-if-the-remote-screen-goes-blank-or-shows-no-hdmi-signal}

KVM을 통해 제어 대상 장치에 액세스할 때 원격 화면이 비어 있거나 HDMI 신호가 표시되지 않으면 아래 단계에 따라 문제를 해결하세요.

![white screen](https://static.gl-inet.com/docs/kvm/faq/blank_screen/white_screen.png){class="glboxshadow"}
<small>(백색 화면)</small>

![black screen](https://static.gl-inet.com/docs/kvm/faq/blank_screen/black_screen.png){class="glboxshadow"}
<small>(검은 화면)</small>

먼저 영상 전송과 관련이 있는지 확인해 보세요. KVM에 로그인하고 **Session** -> **Video**(Comet Q에서는 **Settings** -> **Video**)로 이동하여 **Transfer**를 **Direct**로 설정하세요.

![change transfer](https://static.gl-inet.com/docs/kvm/faq/blank_screen/change_transfer.png){class="glboxshadow" width="360"}

문제가 지속되면 아래 나열된 가능한 원인을 하나씩 확인하세요.

## 하드웨어 연결 확인 {#check-hardware-connection}

1. **HDMI 케이블 불량**

    노후된 HDMI 케이블, 산화된 커넥터 또는 내부 파손으로 인해 신호 전송이 중단될 수 있습니다. 고품질 HDMI 케이블로 교체하세요.

    KVM 콘솔에서 HDMI 신호 상태를 확인할 수도 있습니다. 오른쪽 하단에 있는 모니터 아이콘을 찾아 "No HDMI signal"이 표시되는지 확인하세요.

    ![no HDMI signal](https://static.gl-inet.com/docs/kvm/faq/blank_screen/no_hdmi_signal.png){class="glboxshadow"}

2. **잘못된 포트 연결**

    제어 대상 장치가 데스크톱 PC인 경우 KVM의 **HDMI IN** 포트가 데스크톱 그래픽 카드 또는 마더보드의 HDMI OUT 포트에 연결되어 있는지 확인하세요. 플러그가 끝까지 삽입되어 단단히 고정되었는지 확인하세요. HDMI 출력이 여러 개인 장치(예: 외장 GPU + 마더보드 출력)의 경우 다른 포트로 바꿔 연결해 보세요.

    제어 대상 장치가 노트북인 경우 KVM의 **HDMI IN** 포트가 노트북의 HDMI OUT 포트에 연결되어 있는지 확인하세요.

    팁: 일부 KVM 모델(예: Comet Pro 및 Comet 5G)에는 2개의 HDMI 포트가 있습니다. 제어 대상 장치의 HDMI 케이블이 KVM의 HDMI IN 포트에 연결되어 있는지 확인하세요. HDMI OUT에 연결하면 KVM 콘솔에서 HDMI 신호가 감지되지 않습니다.

3. **어댑터 변환 방향 오류**

    HDMI 어댑터가 필요한 경우 **VGA-to-HDMI** 어댑터를 사용하여 제어 대상 장치를 GL.iNet KVM의 HDMI IN 포트에 연결하세요.

    이 연결에 HDMI-to-VGA 어댑터를 사용하면 비디오 신호가 제대로 전송되지 않아 빈 화면이 나타납니다.

    ![adapter comparison](https://static.gl-inet.com/docs/kvm/faq/blank_screen/adapter_comparison.png){class="glboxshadow"}

## 브라우저 설정 확인 {#check-browser-settings}

브라우저를 통해 제어 대상 장치에 액세스할 때 빈 화면 문제가 발생하는 경우 다음 방법을 시도해 보세요.

1. **다른 브라우저에서도 테스트하세요.** Chrome, Firefox, Edge 등을 사용해 문제가 브라우저에 국한된 것인지 확인하세요.

2. **WebRTC 유출 방지 또는 제어 확장 프로그램을 끄세요.** WebRTC 연결에 영향을 줄 수 있는 확장/플러그인을 웹 브라우저에 설치한 경우 해당 기능을 비활성화하고 다시 테스트하세요. 브라우저의 Settings -> Privacy & Security로 이동하여 웹 브라우저가 WebRTC 연결을 허용하는지 확인할 수도 있습니다.

    ![webrtc](https://static.gl-inet.com/docs/kvm/faq/blank_screen/webrtc.png){class="glboxshadow"}

## 제어 대상 장치 상태 및 설정 확인 {#check-controlled-device-status-and-settings}

1. **장치 전원 꺼짐 또는 절전 모드**

    제어 대상 장치가 완전히 켜져 있는지, 전원 관리 설정에 따라 절전 또는 최대 절전 모드로 전환되지 않았는지 확인하세요. 필요하면 장치의 버튼을 눌러 절전 모드에서 해제하세요.

2. **제어 대상 장치의 그래픽 카드 드라이버 문제**

    제거되거나 손상된 그래픽 카드 드라이버로 인해 비디오가 출력되지 않을 수 있습니다. 제어 대상 장치의 그래픽 카드 드라이버를 업데이트하거나 로컬로 로그인한 후 다시 설치하세요.

3. **외장 또는 내장 그래픽 포트 연결 오류**

    제어 대상 장치에 외장 그래픽 카드와 내장 그래픽이 모두 있는 경우 HDMI 케이블이 올바른 그래픽 포트에 연결되어 있는지 확인하세요(예: 외장 그래픽 카드가 설치되어 있으면 HDMI 케이블을 외장 그래픽 포트에 연결).

4. **제어 대상 장치의 디스플레이 설정 문제(드문 경우)**

    GL.iNet KVM이 제어 대상 장치에 연결되면 최적의 성능을 위해 모니터의 EDID를 읽어 디스플레이 출력을 자동으로 조정합니다. 대부분의 경우 기본 EDID 구성은 대부분의 시나리오에 적합하며 수정할 필요가 없습니다.

    제어 대상 장치가 표준 모니터와 호환되는 경우 GLKVM을 통해 액세스할 때 빈 화면이나 디스플레이 문제가 발생할 가능성이 거의 없습니다. 그러나 몇 가지 특정 호환성 문제(예: Linux 시스템 + ASUS 모니터)로 인해 GLKVM을 사용할 때 빈 화면이 나타날 수 있습니다.

    제어 대상 장치가 표준 모니터와 호환되는지, 특정 모니터와 호환성 문제가 있는지 확인하세요.

5. **해상도 문제**

    GLKVM이 특정 운영 체제(예: Proxmox VE Hypervisor)에 연결된 경우 사용 가능한 디스플레이 해상도를 올바르게 협상하지 못해 디스플레이 문제가 발생할 수 있습니다. 이 문제는 제어 대상 장치의 해상도를 수동으로 조정하여 해결할 수 있습니다.

    다음은 참고용으로 Proxmox VE Hypervisor의 시스템 해상도를 수정하는 방법에 대한 가이드입니다.

    1. PVE 터미널을 열고 아래 명령을 입력하여 `/etc/default/grub` 파일을 편집하세요.

        ```
        nano /etc/default/grub
        ```

    2. 다음 줄을 추가하세요.

        ```
        GRUB_CMDLINE_LINUX_DEFAULT="quiet gfxpayload=text nomodeset"
        ```

    3. `#`를 제거하여 `GRUB_GFXMODE` 행의 주석 처리를 제거하고 `1024x768`과 같이 원하는 해상도를 설정하세요.

        ```
        GRUB_GFXMODE=1024x768
        ```

    4. `Ctrl + O`를 누르고 Enter를 눌러 설정을 저장하세요.

    5. `Ctrl + X`를 눌러 nano 편집기를 종료하세요.

    6. 구성을 적용하려면 아래 명령을 입력하세요.

        ```
        update-grub
        ```

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

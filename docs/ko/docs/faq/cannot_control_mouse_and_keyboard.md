# 마우스와 키보드를 제어할 수 없으면 어떻게 해야 하나요? {#what-should-i-do-if-i-cannot-control-the-mouse-and-keyboard}

모든 케이블이 올바르게 연결되어 있어도 KVM을 통해 제어 대상 장치의 마우스 및 키보드를 제어할 수 없는 경우 다음과 같은 몇 가지 제안 사항을 따르십시오.

1. 배선을 확인하십시오.

    Comet(GL-RM1)을 예로 들어보겠습니다. 두 개의 USB Type-C 포트가 있습니다.

    - 측면에는 전원 입력(전원 어댑터 연결)용으로 "5V 2A"라고 표시되어 있습니다.
    - 뒷면의 다른 하나에는 마우스 및 키보드 로고가 있으며, 제어 대상 장치의 USB 포트에 연결하여 키보드 및 마우스 신호를 수신합니다.

    이 두 가지 연결을 혼합하면 KVM 장치가 시작되지 않고 마우스와 키보드가 응답하지 않게 됩니다.

    두 Type-C 인터페이스가 올바르게 연결되어 있는지 확인하세요.

    ![gl-rm1 ports](https://static.gl-inet.com/docs/kvm/faq/cannot_control_mouse/gl-rm1-ports.png){class="glboxshadow gl-80-desktop"}

2. USB 케이블을 확인하세요.

    포함된 USB 케이블을 사용하세요. 제어 대상 장치의 USB 포트를 KVM의 USB 포트에 연결하고 데이터 전송을 지원하는지 확인하세요.

    데이터 전송이 가능한 케이블만 원격 장치의 키보드 및 마우스 제어를 허용합니다.

    USB 케이블을 다시 연결하고 제어 대상 장치를 다시 시작하십시오.

3. 마우스 모드를 상대 모드로 전환합니다.

    KVM에 로그인하고 **Session** -> **Mouse**(Comet Q에서는 **Settings** -> **Audio&Keyboard&Mouse**)로 이동합니다. **Mouse Mode**를 **Relative**로 설정하고 문제가 해결되었는지 확인하세요.

    ![mouse mode](https://static.gl-inet.com/docs/kvm/faq/cannot_control_mouse/mouse_mode.jpg){class="glboxshadow"}

4. 가상 미디어를 비활성화합니다.

    KVM에 로그인하고 가상 미디어로 이동한 후 점 3개 아이콘을 클릭하고 비활성화합니다.

    ![disable virtual media](https://static.gl-inet.com/docs/kvm/faq/cannot_control_mouse/disable_virtual_media.png){class="glboxshadow" width="422"}

    이는 가상 미디어가 활성화되면 KVM이 제어 대상 장치에 연결된 USB 저장 드라이브를 시뮬레이션할 수 있기 때문입니다. 그러나 일부 장치에서는 알 수 없는 USB 저장 드라이브를 감지하면 모든 USB 입력이 비활성화되어 마우스와 키보드가 응답하지 않을 수 있습니다.

5. 장치 ID를 변경합니다.

    KVM에 로그인하고 **Settings** -> **USB Devices** -> **Device Identity**(Comet Q의 경우 **Settings** -> **System** -> **Device Identity**)로 이동합니다. 제어 대상 장치가 인식하는 ID를 변경합니다.

    ![change device identity](https://static.gl-inet.com/docs/kvm/faq/cannot_control_mouse/change_device_identity.png){class="glboxshadow"}

6. KVM의 펌웨어를 최신 버전으로 업그레이드하십시오. [KVM 펌웨어 다운로드 센터](https://dl.gl-inet.com/kvm){target="_blank"}

7. 오작동하는 드라이버가 있는지 제어 대상 컴퓨터의 장치 관리자를 확인하십시오.

8. 제어 대상 기기가 IT 보안 소프트웨어에 의해 차단되어 있는지 확인하세요.

---

아직도 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

# KVM의 전원이 켜지지 않으면 어떻게 해야 합니까? {#what-should-i-do-if-my-kvm-does-not-power-on}

전원 케이블이 연결된 상태에서 KVM 장치가 시작되지 않으면 다음 방법을 사용하여 문제를 해결하세요.

1. 전원 케이블이 올바른 USB Type-C 포트에 연결되어 있는지 확인하세요.

    Comet (GL-RM1)을 예로 들어 보겠습니다. 두 개의 USB Type-C 포트가 있습니다. 하나는 전원 입력용(전원 어댑터에 연결)이고 다른 하나는 신호 전송용(USB 케이블로 제어 대상 장치에 연결)입니다.

    두 포트가 서로 바뀌면 KVM의 전원이 켜지지 않고 마우스와 키보드가 입력에 응답하지 않습니다.

    이더넷 포트 옆에 있는 USB Type-C 포트에 전원 케이블을 연결하세요.

    ![plug in power cable](https://static.gl-inet.com/docs/kvm/faq/power_cable_connected_but_device_unpowered/plug_in_power_cable.jpg){class="glboxshadow"}

2. 일반적인 5V 2A 전원 어댑터를 사용하여 LED가 켜지는지 테스트하고 확인하세요.

    PD 프로토콜 전원 어댑터는 사용하지 마세요.

    LED가 파란색으로 계속 켜져 있으면 장치가 시작 중임을 나타냅니다.

3. 공장 설정을 복원하려면 Reset 버튼을 8초 넘게 길게 누르세요.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

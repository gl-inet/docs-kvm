# GLKVM 앱을 통한 원격 액세스 시 연결 실패 {#connection-failed-when-remote-access-via-glkvm-app}

GLKVM 앱을 통해 원격으로 액세스할 때 KVM 장치가 앱에서 Online으로 표시되지만 클릭하면 "Connecting"에서 멈추는 문제가 발생할 수 있습니다.

![device online](https://static.gl-inet.com/docs/kvm/faq/connection_failed_when_remotely_accessing_via_glkvm/device_online.png){class="glboxshadow"}

![connecting](https://static.gl-inet.com/docs/kvm/faq/connection_failed_when_remotely_accessing_via_glkvm/connecting.png){class="glboxshadow"}

문제 해결 가이드:

1. 네트워크 연결이 안정적인지 확인하세요.

    KVM이 안정적인 인터넷에 연결되어 있는지 확인하세요. LED가 흰색으로 계속 켜져 있으면 네트워크 연결이 정상임을 나타냅니다.

2. 네트워크 방화벽 규칙을 확인하세요.

    로컬 방화벽을 일시적으로 비활성화하거나 GL.iNet 관련 도메인(예: glkvm.com)을 방화벽 허용 목록에 추가하세요. 변경 사항을 적용한 후 연결을 다시 시도하십시오.

    다음은 참고용으로 Sky Network의 방화벽 규칙을 수정하는 단계입니다.

    ??? note "Sky Network(예: Sky Max Hub)"

        Sky Network의 보안 기능이 도메인 이름 `glkvm.com`을 의심스러운 사이트로 식별하여 액세스를 차단할 수 있습니다. Sky 앱을 통해 제한을 해제할 수 있습니다.<br>

        1. MySky 앱을 열고 **Broadband** -> **Advanced Security**로 이동하여 GL.iNet 관련 도메인이 제한되어 있는지 확인하세요.

            ![mysky-1](https://static.gl-inet.com/docs/kvm/faq/connection_failed_when_remotely_accessing_via_glkvm/mysky-1.png){class="glboxshadow"}

        2. 도메인이 차단된 것으로 확인되면 아래쪽 화살표를 클릭하여 세부 정보를 확인한 다음 **Allow Access**를 선택하여 제한을 차단 해제하세요.

            ![mysky-2](https://static.gl-inet.com/docs/kvm/faq/connection_failed_when_remotely_accessing_via_glkvm/mysky-2.png){class="glboxshadow" width="300"}

3. 제어 장치에서 VPN/프록시를 비활성화합니다.

    GLKVM 앱을 실행하는 장치에 VPN 또는 프록시 서비스가 활성화되어 있지 않은지 확인하세요. 연결을 방해할 수 있습니다.

4. 가능하면 KVM을 다시 시작하십시오.

    일시적인 네트워크 또는 소프트웨어 문제를 해결하려면 가능한 경우 KVM 장치를 물리적으로 다시 시작하세요.

    KVM 장치 근처에 있지 않은 경우 GLKVM 앱을 통해 원격으로 재부팅할 수 있습니다.

    1. 장치 목록에서 장치 오른쪽 상단에 있는 **Manage**를 클릭하세요.

        ![app reboot 1](https://static.gl-inet.com/docs/kvm/faq/connection_failed_when_remotely_accessing_via_glkvm/app_reboot_1.png){class="glboxshadow"}

    2. **More**를 클릭하고 **Reboot**를 선택합니다.

        ![app reboot 2](https://static.gl-inet.com/docs/kvm/faq/connection_failed_when_remotely_accessing_via_glkvm/app_reboot_2.png){class="glboxshadow"}

추가 기술 참고 사항:

1. 도메인의 DNS 이름 확인이 정상적으로 작동하는지 확인하세요.

2. 표준 KVM/원격 액세스 포트로의 아웃바운드 트래픽이 차단되지 않았는지 확인하십시오.

3. 기업 네트워크의 경우 잠재적인 트래픽 필터링 정책에 관해 IT 관리자에게 문의하세요.

---

아직도 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

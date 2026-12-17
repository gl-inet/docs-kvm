# GL.iNet KVM을 어떻게 공장 초기화합니까? {#how-do-i-factory-reset-my-glinet-kvm}

## 방법 1: 물리적 재설정 버튼 사용 {#method-1-use-the-physical-reset-button}

KVM의 전원이 켜져 있고 시작이 완료되었는지 확인하세요.

물리적 RESET 버튼을 **8~10초** 동안 길게 눌렀다가 놓으세요. KVM에 재설정 핀홀이 있는 경우 핀을 사용하여 핀홀 안의 버튼을 8초 동안 누른 다음 놓으세요. Comet X (GL-RM4PE)에서는 전면 패널의 스위치 버튼을 사용하세요.

KVM이 자동으로 다시 시작될 때까지 기다리세요. 초기화 중에는 전원을 분리하지 마세요.

KVM 전원을 켜는 동안 재설정 버튼을 누르지 마세요. 연결된 컴퓨터나 ATX 보드의 재설정 버튼을 사용하지 마세요.

## 방법 2: 로컬 웹 인터페이스 사용 {#method-2-use-the-local-web-interface}

컴퓨터와 KVM을 동일한 로컬 네트워크에 연결하세요. 브라우저에서 KVM의 로컬 IP 주소를 열고 로그인하세요. [웹 브라우저를 통해 로컬로 KVM에 액세스하는 방법](local_access_via_browser.md)을 참조하세요.

KVM이 펌웨어 v1.10 이상을 실행 중인 경우 오른쪽 상단에서 **Settings**를 열고 **System** -> **Reset Device**로 이동하세요. **Reset**을 클릭하고 확인한 다음 KVM이 자동으로 다시 시작될 때까지 기다리세요. 초기화 중에는 전원을 분리하지 마세요.

![reset 1](https://static.gl-inet.com/docs/kvm/faq/factory_reset/reset1.png){class="glboxshadow"}

KVM이 펌웨어 v1.9 이하를 실행 중인 경우 왼쪽 상단에서 **Settings**를 열고 **System** -> **Reset KVM**으로 이동하세요. **Reset**을 클릭하고 확인한 다음 KVM이 자동으로 다시 시작될 때까지 기다리세요. 초기화 중에는 전원을 분리하지 마세요.

![reset 2](https://static.gl-inet.com/docs/kvm/faq/factory_reset/reset2.png){class="glboxshadow"}

## 재설정 후 {#after-the-reset}

공장 초기화는 KVM의 사용자 정의 설정을 지웁니다. KVM의 로컬 IP 주소는 다시 시작한 후 변경될 수 있습니다. 로컬 웹 인터페이스를 다시 열고 초기 설정 안내에 따라 관리자 비밀번호를 설정한 다음 필요한 설정을 수동으로 다시 구성하세요.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

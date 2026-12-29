# NetBird를 통해 원격으로 KVM에 액세스하는 방법 {#how-to-access-kvm-remotely-via-netbird}

> 참고: 이 기능을 사용하기 전에 GL-RMQ1은 펌웨어 v1.10.1 이상으로, 다른 모델은 v1.9.0 이상으로 업그레이드하세요.

[NetBird](https://netbird.io/){target="_blank"}는 가정 및 기업용 보안 사설 네트워크를 구축할 수 있는 오픈 소스 제로 트러스트 네트워킹 플랫폼입니다. WireGuard® 기반 오버레이 네트워크인 NetBird를 사용하면 언제 어디서나 장치에 안전하게 액세스할 수 있습니다.

GL.iNet KVM은 NetBird를 통합하여 원격 액세스를 위해 KVM을 NetBird 가상 네트워크에 연결할 수 있습니다. GLKVM 앱을 설치하거나 클라우드 서비스를 사용할 필요가 없습니다.

NetBird를 통해 GL.iNet KVM에 원격으로 액세스하려면 다음 단계를 따르세요.

## KVM을 NetBird에 연결 {#bind-kvm-to-netbird}

**시작하기 전에 KVM과 제어 장치를 동일한 로컬 네트워크에 연결하세요.**

1. 도메인이나 IP 주소를 사용하여 로컬로 KVM 콘솔에 로그인한 다음 **Apps Center** -> **NetBird**로 이동하세요. NetBird를 활성화하고 **Bind Device**를 클릭하세요.

    ![bind device](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/1-bind-device.png){class="glboxshadow"}

2. 장치 확인 페이지로 리디렉션됩니다. **Confirm**을 클릭하세요.

    ![confirm device](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/2-confirm.png){class="glboxshadow"}

3. NetBird 계정에 로그인하세요. 계정이 없다면 먼저 회원가입을 하세요.

    ![netbird sign in](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/3-signin.png){class="glboxshadow"}

4. 로그인하면 KVM 장치가 자동으로 계정에 연결됩니다.

    ![kvm connected](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/4-connected.png){class="glboxshadow"}

    NetBird 대시보드의 **Peers** 페이지에 나열된 KVM을 볼 수도 있습니다.

    ![netbird dashboard](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/5-dashboard.png){class="glboxshadow"}

## 제어 장치 연결 {#bind-the-controlling-device}

아래 예에서는 Windows 노트북(제어 장치)을 NetBird 네트워크에 연결하는 방법을 보여줍니다.

1. [여기](https://app.netbird.io/install){target="_blank"}에서 노트북에 NetBird를 설치하세요.

    ![install netbird](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/6-install.png){class="glboxshadow"}

2. 노트북에서 NetBird를 실행하고 동일한 NetBird 네트워크에 추가하세요.

    NetBird는 바탕 화면에 별도의 창/UI를 표시하지 않습니다. 시스템 트레이(오른쪽 하단)에 아이콘으로만 상주합니다. 모든 작업은 마우스 오른쪽 버튼 클릭 메뉴를 통해 수행됩니다.

    NetBird 아이콘을 마우스 오른쪽 버튼으로 클릭하고 **Connect**를 클릭하세요.

    ![pc connect](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/7-pc-connect.png){class="glboxshadow gl-50-desktop"}

3. 팝업 창에서 **Accept**를 클릭하여 권한을 부여하세요.

    ![authorize](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/8-authorize.png){class="glboxshadow"}

    노트북이 계정에 자동으로 연결되고 동일한 NetBird 네트워크에 추가됩니다.

    ![pc connected](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/9-login-success.png){class="glboxshadow"}

4. NetBird 대시보드의 **Peers** 페이지에는 KVM과 제어 노트북이라는 두 개의 장치가 있습니다.

    ![netbird dashboard](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/10-dashboard.png){class="glboxshadow"}

## NetBird를 통한 원격 액세스 {#remote-access-via-netbird}

아래 예에서는 NetBird 가상 IP 주소를 통해 KVM 콘솔에 원격으로 액세스하는 방법을 보여줍니다.

1. 노트북에서 NetBird 대시보드에 로그인하고 **Peers**로 이동하세요.

    KVM 장치를 찾아 해당 **NetBird IP**(이 예에서는 `100.100.141.229`)를 클릭하여 가상 IP를 복사하세요.

    ![kvm netbird ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/11-kvm-netbird-ip.png){class="glboxshadow"}

    공용 IP, 도메인, 지역 등의 자세한 내용을 보려면 IP 주소 위에 커서를 올리세요.

2. 새 브라우저 탭을 열고 복사한 NetBird IP를 주소 표시줄에 붙여넣고 Enter 키를 누르세요. GLKVM 로그인 페이지로 리디렉션됩니다.

    ![remote access login](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/12-ip-login.png){class="glboxshadow"}

    로그인하려면 관리자 비밀번호를 입력하세요. 이제 NetBird IP를 통해 GL.iNet KVM 및 제어 대상 장치에 액세스할 수 있습니다.

    ![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_netbird/12-ip-access.png){class="glboxshadow"}

    **팁**: 이 NetBird IP에 처음 접속할 때 개인 정보 보호 오류가 나타날 수 있습니다. 계속하려면 **Advanced** -> **Proceed**를 클릭하기만 하면 됩니다. 자세한 내용은 [브라우저의 개인정보 보호 오류](privacy_error_from_your_browser.md){target="_blank"}를 참조하세요.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

# ZeroTier를 통해 원격으로 KVM에 액세스하는 방법 {#how-to-access-kvm-remotely-via-zerotier}

> 참고: 이 기능을 사용하기 전에 KVM 펌웨어를 v1.8.0으로 업그레이드하세요.

GL.iNet KVM은 ZeroTier를 통합하여 원격 액세스를 위해 KVM을 ZeroTier 네트워크에 연결할 수 있습니다. GLKVM 앱을 설치하거나 클라우드 서비스를 사용할 필요가 없습니다.

ZeroTier를 통해 GL.iNet KVM에 원격으로 액세스하려면 다음 단계를 따르세요.

## ZeroTier 활성화 {#enable-zerotier}

**시작하기 전에 KVM과 제어 장치를 동일한 로컬 네트워크에 연결하세요.**

1. 제어 장치에서 브라우저를 여세요. 더 나은 호환성을 위해 Chrome 또는 Edge를 권장합니다.

2. 도메인 또는 IP 주소를 사용하여 KVM 콘솔에 로컬로 로그인하세요. 여기서는 로컬 IP 주소를 예로 사용합니다.

    주소 표시줄에 KVM의 **LAN IP address**(터치스크린이나 라우터에 있음)를 입력하세요. GLKVM 로그인 페이지로 이동됩니다. 관리자 비밀번호를 입력하세요.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/1_local_access.png){class="glboxshadow"}

3. 로그인 후 **Apps Center** -> **ZeroTier**로 이동하세요. ZeroTier를 활성화하면 아래와 같이 노란색 프롬프트가 표시됩니다.

    하이퍼링크 또는 [여기](https://my.zerotier.com/){target="_blank"}를 클릭하여 ZeroTier Central에 로그인하고 ZeroTier 네트워크를 생성하세요.

    ![enable zerotier](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/2_enable_zerotier.png){class="glboxshadow"}

## KVM을 ZeroTier에 연결 {#bind-kvm-to-zerotier}

1. [ZeroTier](https://my.zerotier.com/){target="_blank"}에 처음 로그인하는 경우 ZeroTier Central을 선택해야 할 수도 있습니다.

    ![select central](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/3_select_central.png){class="glboxshadow"}

    계속 진행하려면 적절한 버전을 선택하세요. 여기서는 **New Central**을 예로 들어보겠습니다.

    이메일과 비밀번호로 로그인하세요. 계정이 없다면 먼저 회원가입을 하세요.

    ![zerotier signin](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/4_zerotier_signin.png){class="glboxshadow"}

2. 로그인 후 조직을 생성하세요.

    ![create organization](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/5_create_org.png){class="glboxshadow"}

3. 요금제를 선택하세요. 여기서는 장치 10개, 네트워크 관리자 1명, 네트워크 1개가 포함된 **Personal** 요금제를 예로 선택합니다. 더 많은 네트워크를 생성하거나, 더 많은 장치를 추가하거나, 사용자 지정 경로 및 DNS를 추가해야 하는 경우 Essential 또는 Scale 요금제를 선택하세요.

    ![select plan](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/6_select_plan.png){class="glboxshadow"}

4. 이제 ZeroTier 네트워크가 생성되었습니다. 16자리 영숫자 문자열인 **Network ID**를 복사하세요. 나중에 ZeroTier 네트워크에 장치를 추가할 때 필요합니다. 이 탭을 열어두세요.

    ![network id](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/7_copy_network_id.png){class="glboxshadow"}

5. KVM 콘솔로 돌아가서 **Apps Center** -> **ZeroTier**로 이동하세요. **Network ID**를 찾아 **Set**을 클릭하세요.

    ![network id](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/8_set_network_id1.png){class="glboxshadow"}

    팝업창에 **Network ID**를 붙여넣고 **Confirm**을 클릭하세요.

    ![network id](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/8_set_network_id2.png){class="glboxshadow"}

    콘솔에 이 장치에 대한 승인이 필요하다는 노란색 메시지가 표시됩니다.

    ![authorize1](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/9_authorize1.png){class="glboxshadow"}

6. ZeroTier Central로 돌아가세요. 승인을 기다리는 장치(KVM)가 표시됩니다. **Authorize**를 클릭하세요.

    ![authorize2](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/9_authorize2.png){class="glboxshadow"}

    승인되면 아래와 같이 상태가 녹색의 Authorized로 변경됩니다.

    ![authorized1](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/10_authorized1.png){class="glboxshadow"}

    KVM 콘솔에서는 아래와 같이 **Network ID** 및 **Virtual IP**도 볼 수 있습니다.

    ![authorized2](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/10_authorized2.png){class="glboxshadow"}

## 제어 장치 연결 {#bind-the-controlling-device}

아래 예에서는 Windows 노트북(제어 장치)을 ZeroTier 네트워크에 연결하는 방법을 보여줍니다.

1. [여기](https://www.zerotier.com/download/){target="_blank"}에서 노트북에 ZeroTier를 설치하세요.

2. 노트북에서 ZeroTier를 실행하고 동일한 ZeroTier 네트워크에 추가하세요.

    ZeroTier는 바탕 화면에 별도의 창/UI를 표시하지 않습니다. 시스템 트레이(오른쪽 하단)에 아이콘으로만 상주합니다. 모든 작업은 마우스 오른쪽 버튼 클릭 메뉴를 통해 수행됩니다.

    ZeroTier 아이콘을 마우스 오른쪽 버튼으로 클릭하고 **Join New Network**를 클릭하세요. 팝업 창에서 동일한 **Network ID**를 입력하여 이 PC를 동일한 ZeroTier 네트워크에 추가하세요.

    ![join network](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/11_pc_join_network.jpg){class="glboxshadow"}

    그런 다음 ZeroTier Central로 이동하여 Pending 상태의 장치를 찾아 승인하세요.

    ![authorize](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/12_authorize.png){class="glboxshadow"}

3. 승인되면 아래와 같이 상태가 녹색의 Authorized로 변경됩니다.

    ![authorized](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/13_authorized.png){class="glboxshadow"}

4. 이제 KVM과 노트북이 모두 동일한 ZeroTier 네트워크에 추가되었습니다. 아래와 같이 네트워크 ID로 알 수 있습니다.

    ![same zt network](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/14_same_zt_network.png){class="glboxshadow"}

## ZeroTier를 통한 원격 액세스 {#remote-access-via-zerotier}

아래 예는 ZeroTier IP 주소를 통해 KVM 콘솔에 원격으로 액세스하는 방법을 보여줍니다.

1. 노트북에서 계정으로 ZeroTier Central에 로그인하고 KVM 장치를 찾은 다음 **ZT IP**를 클릭하여 복사하세요.

    ![zerotier ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/15_zerotier_ip.png){class="glboxshadow"}

2. 새 브라우저 탭을 열고 복사한 ZeroTier IP를 주소 표시줄에 붙여넣고 Enter 키를 누르세요. GLKVM 로그인 페이지로 리디렉션됩니다.

    로그인하려면 관리자 비밀번호를 입력하세요. 이제 ZeroTier IP를 통해 GL.iNet KVM 및 제어 대상 장치에 액세스할 수 있습니다.

    ![remote access](https://static.gl-inet.com/docs/kvm/faq/remote_access_via_zerotier/16_remote_access.png){class="glboxshadow"}

    **팁**: 이 ZeroTier IP에 처음 접속할 때 개인 정보 보호 오류가 나타날 수 있습니다. 계속하려면 **Advanced** -> **Proceed**를 클릭하기만 하면 됩니다. 자세한 내용은 [브라우저의 개인정보 보호 오류](privacy_error_from_your_browser.md){target="_blank"}를 참조하세요.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

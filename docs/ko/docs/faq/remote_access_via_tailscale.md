# Tailscale을 통해 원격으로 KVM에 액세스하는 방법 {#how-to-access-kvm-remotely-via-tailscale}

GL.iNet KVM은 Tailscale을 통합하여 원격 액세스를 위해 KVM을 Tailscale 가상 네트워크에 연결할 수 있습니다. GLKVM 앱을 설치하거나 클라우드 서비스를 사용할 필요가 없습니다. 이는 제어 장치가 Windows, macOS, Android 또는 iOS를 실행하지 않는 경우(따라서 GLKVM 앱을 설치할 수 없는 경우) 또는 GLKVM 앱 또는 클라우드 서비스를 사용하지 않으려는 경우에 특히 유용합니다.

Tailscale을 통해 GL.iNet KVM에 원격으로 액세스하려면 다음 단계를 따르세요.

## KVM을 Tailscale에 연결 {#bind-kvm-to-tailscale}

**시작하기 전에 KVM과 제어 장치를 동일한 로컬 네트워크에 연결하세요.**

1. 제어 장치에서 브라우저를 여세요. 더 나은 호환성을 위해 Chrome 또는 Edge를 권장합니다.

2. 도메인 또는 IP 주소를 사용하여 KVM 콘솔에 로컬로 로그인하세요. 여기서는 기본 도메인을 예로 사용합니다.

    주소 표시줄에 `glkvm.local`을 입력하세요. GLKVM 로그인 페이지로 이동됩니다. 관리자 비밀번호를 입력하세요.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

3. 로그인 후 **Apps Center** -> **Tailscale**로 이동하세요. Tailscale을 활성화하고 **Bind Device**를 클릭하세요.

    ![enable tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enable_tailscale.png){class="glboxshadow"}

4. Tailscale 로그인 페이지로 이동됩니다. 이메일을 입력하여 로그인하세요.

    ![log in tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

5. 로그인하면 glkvm 장치를 Tailnet에 연결하려고 한다는 메시지가 페이지에 표시됩니다. **Connect**를 클릭하세요.

    ![connect kvm to tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_kvm_to_tailscale.png){class="glboxshadow"}

    그러면 KVM 장치가 tailnet에 성공적으로 연결됩니다.

    ![bind kvm successful](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_kvm_successful.png){class="glboxshadow"}

6. **glkvm**이라는 레이블이 붙은 장치가 **Machines** 아래에 표시되는 Tailscale 콘솔로 리디렉션됩니다.

    ![tailscale console 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_1.png){class="glboxshadow"}

## 제어 장치 연결 {#bind-the-controlling-device}

아래 예는 Windows 노트북(제어 장치)을 Tailscale 네트워크에 연결하는 방법을 보여줍니다.

1. [여기](https://tailscale.com/download){target="_blank"}에서 노트북에 Tailscale을 설치하세요.

2. 노트북에서 Tailscale을 실행하고 동일한 이메일로 로그인하세요.

    ![log in tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

3. 로그인하면 페이지에 노트북(즉, 제어 장치)을 Tailnet에 연결하려고 한다는 메시지가 표시됩니다. **Connect**를 클릭하세요.

    ![connect pc to tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_pc_to_tailscale.png){class="glboxshadow"}

    그러면 노트북이 tailnet에 성공적으로 연결됩니다.

    ![bind pc successful](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_pc_successful.png){class="glboxshadow"}

4. Tailscale 콘솔로 리디렉션되며, 여기서 제어 장치도 **Machines** 아래에 표시됩니다.

    ![tailscale console 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_2.png){class="glboxshadow"}

## Tailscale을 통한 원격 액세스 {#remote-access-via-tailscale}

Tailscale 콘솔에서 glkvm의 **Address**(이 예에서는 `100.104.185.26`)를 클릭하세요.

![get virtual ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/get_vitual_ip.png){class="glboxshadow"}

다음 네 가지 값이 표시됩니다.

- glkvm(장치 이름)
- glkvm.tail1fd0.ts.net(Tailscale 할당 도메인)
- fd7a:115c:a1e0:301:b92f(가상 IPv6)
- 100.104.185.26(가상 IPv4).

장치 식별 및 가상 네트워크 통신을 위해 Tailscale에 의해 할당됩니다. Tailscale 할당 도메인, 가상 IPv4 및 가상 IPv6를 사용하여 KVM 장치에 원격으로 액세스할 수 있습니다.

가상 IPv4를 예로 들어 보겠습니다.

1. KVM 장치의 가상 IPv4 주소를 복사하세요.

2. 새 탭을 열고 주소 표시줄에 IP 주소를 붙여넣으세요.

    ![access virtual ip](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enter_vitual_ip.png){class="glboxshadow"}

    개인 정보 보호 오류가 나타날 수 있습니다. [이 개인 정보 보호 오류가 발생하는 이유는 무엇입니까?](privacy_error_from_your_browser.md){target="_blank"}

    ![privacy error](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/privacy_error.png){class="glboxshadow"}

    **Advanced**를 클릭한 다음 **Proceed to 100.104.185.26**을 클릭하세요. GLKVM 로그인 페이지로 리디렉션됩니다.

    ![proceed](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/proceed.png){class="glboxshadow"}

3. 로그인하려면 관리자 비밀번호를 입력하세요. 이제 Tailscale 가상 IP를 통해 GL.iNet KVM 및 제어 대상 장치에 액세스할 수 있습니다.

    ![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/remote_access_via_tailscale.png){class="glboxshadow"}

## KVM을 출구 노드로 설정 {#set-up-kvm-as-an-exit-node}

Tailscale을 통해 KVM에 원격으로 액세스할 때 KVM을 **Exit Node**로 설정하여 제어 장치의 인터넷 트래픽이 KVM의 네트워크를 통과하도록 할 수도 있습니다. Tailscale을 통해 KVM 콘솔에 원격으로 액세스하기만 하는 경우에는 이 설정이 필요하지 않습니다.

아래 단계에 따라 **glkvm**을 Tailscale 출구 노드로 설정하세요. 이 예에서는 노트북을 제어 장치로 사용합니다.

시작하기 전에 KVM과 노트북이 동일한 Tailscale 네트워크에 연결되어 있고 KVM이 인터넷에 연결되어 있는지 확인하세요.

1. KVM 콘솔에 로그인하고 **Apps Center** -> **Tailscale**로 이동하세요. **Exit Node** 옆의 **Run** 확인란을 선택하세요.

    ![exit node 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-1.png){class="glboxshadow"}

2. [Tailscale 관리 콘솔](https://login.tailscale.com/admin/machines)을 열고 장치 목록에서 KVM 장치를 찾으세요. 장치 이름 아래에 **Exit Node** 레이블이 표시됩니다.

    ![exit node 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-2.png){class="glboxshadow"}

    오른쪽의 점 3개 아이콘을 클릭하고 **Edit exit node**를 선택하세요.

    ![exit node 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-3.png){class="glboxshadow"}

    **Allow exit node routing for glkvm**을 선택한 다음 **Save**를 클릭하세요.

    ![exit node 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-4.png){class="glboxshadow"}

    변경 사항이 적용되면 **glkvm** 장치 이름 아래의 **Exit Node** 레이블이 파란색으로 바뀝니다.

    ![exit node 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-5.png){class="glboxshadow"}

3. 노트북의 출구 노드로 glkvm을 선택하세요.

    노트북에서 Tailscale을 실행하세요. 화면 오른쪽 하단의 시스템 트레이에 Tailscale 아이콘이 표시됩니다.

    아이콘을 마우스 오른쪽 버튼으로 클릭하고 **Exit nodes**를 클릭한 다음 glkvm을 선택하세요.

    ![exit node 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-6.png){class="glboxshadow" width=500}

    이제 노트북의 모든 인터넷 트래픽이 glkvm을 통과합니다.

4. 연결을 테스트하세요.

    1. 노트북에서 웹 브라우저를 열고 [ipcheck.ing](https://ipcheck.ing/) 또는 다른 IP 조회 웹사이트에 접속하세요. 페이지에 Tailscale 출구 노드의 공인 IP 주소가 표시되면 노트북이 출구 노드를 통해 인터넷에 액세스하고 있음을 확인할 수 있습니다(이 예에서는 홍콩에 있는 glkvm).

        ![test connectivity 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-1.png){class="glboxshadow" width=600}

    2. `Win+R`을 누르고 `cmd`를 입력한 다음 Enter를 눌러 명령 프롬프트를 여세요. 그런 다음 `tracert google.com`을 실행하여 Google까지의 경로를 추적하세요. 이 예에서는 첫 번째 홉이 glkvm이며, 테스트 트래픽이 KVM 출구 노드를 통과함을 나타냅니다.

        ![test connectivity 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-2.png){class="glboxshadow"}

    3. 비교 테스트를 위해 출구 노드 연결을 해제하세요.

        화면 오른쪽 하단의 시스템 트레이에서 Tailscale 아이콘을 마우스 오른쪽 버튼으로 클릭하고 **Exit nodes**를 클릭한 다음 **None**을 선택하여 출구 노드 사용을 중지하세요.

        ![test connectivity 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-3.png){class="glboxshadow" width=500}

        새 브라우저 탭을 열고 [ipcheck.ing](https://ipcheck.ing/) 또는 다른 IP 조회 서비스에 접속하세요. 이제 로컬 공인 IP 주소가 표시되며, 노트북이 로컬 연결을 통해 인터넷에 액세스하고 있음을 확인할 수 있습니다(이 예에서는 보고타).

        ![test connectivity 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-4.png){class="glboxshadow" width=600}

자세한 내용은 [출구 노드(모든 트래픽 라우팅)](https://tailscale.com/docs/features/exit-nodes)를 참조하세요.

??? note "KVM을 출구 노드로 선택한 후 인터넷에 액세스할 수 없으면 어떻게 해야 하나요?"

    KVM을 출구 노드로 선택한 후 웹사이트가 로드되지 않으면 DNS 확인 문제일 수 있습니다.

    노트북에서 Tailscale 앱을 열고 **Settings**로 이동한 다음 **Tailscale DNS**를 비활성화하세요.

    ![tailscale settings 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale-settings.png){class="glboxshadow"}

    웹사이트를 다시 열어 보세요. **Tailscale DNS**를 비활성화해도 출구 노드는 비활성화되지 않습니다.

## 서브넷 경로 설정 {#set-up-subnet-routes}

Tailscale을 통해 KVM에 원격으로 액세스할 때 **Subnet Routes**를 활성화하면 Tailscale이 설치되지 않은 장치를 포함하여 KVM의 로컬 네트워크에 있는 다른 장치에도 액세스할 수 있습니다. Tailscale을 통해 KVM 콘솔에 원격으로 액세스하기만 하는 경우에는 이 설정이 필요하지 않습니다.

이 예에서는 KVM이 `192.168.8.0/24` 서브넷의 Flint 3 (GL-BE9300) 라우터에 연결되어 있으며, 노트북을 제어 장치로 사용합니다.

시작하기 전에 KVM과 노트북이 동일한 Tailscale 네트워크에 연결되어 있는지 확인하세요.

1. KVM 콘솔에 로그인하고 **Apps Center** -> **Tailscale**로 이동하세요. **Subnet Routes** 옆의 **Run** 확인란을 선택하세요.

    ![subnet 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-1.png){class="glboxshadow"}

    표시된 서브넷이 액세스하려는 로컬 네트워크와 일치하는지 확인하세요(이 예에서는 `192.168.8.0/24`).

2. [Tailscale 관리 콘솔](https://login.tailscale.com/admin/machines)을 열고 장치 목록에서 KVM을 찾으세요.

    ![subnet 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-2.png){class="glboxshadow"}

    오른쪽의 점 3개 아이콘을 클릭하고 **Edit subnet routes**를 선택하세요.

    ![subnet 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-3.png){class="glboxshadow"}

    액세스하려는 서브넷을 선택한 다음 **Save**를 클릭하여 승인하세요.

    ![subnet 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-4.png){class="glboxshadow"}

    변경 사항이 적용되면 **glkvm** 장치 이름 아래의 **Subnets** 레이블이 파란색으로 바뀝니다.

    ![subnet 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-5.png){class="glboxshadow"}

3. 노트북에서 웹 브라우저를 열고 `http://192.168.8.1`에 접속하세요. Flint 3 웹 관리 패널이 로드되면 KVM의 서브넷 경로를 통해 라우터에 성공적으로 액세스한 것입니다.

    경로가 광고된 서브넷의 다른 장치에 액세스하려면 해당 장치의 로컬 IP 주소와 적절한 서비스 포트를 사용하세요. 대상 장치에서 해당 서비스에 대한 액세스를 허용해야 합니다.

    ![subnet 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-6.png){class="glboxshadow"}

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

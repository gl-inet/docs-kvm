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

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

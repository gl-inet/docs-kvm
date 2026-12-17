# Comet X (GL-RM4PE) 빠른 설정 {#comet-x-gl-rm4pe-quick-setup}

## 장치 연결 {#connect-devices}

이 설명서에서 장치 A는 제어 장치, 장치 B는 제어 대상 장치를 의미합니다.

![connect1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/connect1.png){class="glboxshadow"}

1. 이더넷 케이블을 사용하여 Comet X를 PoE 스위치에 연결하거나 5V/3A 전원 어댑터로 전원을 공급합니다.

    ![connect2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/connect2.png){class="glboxshadow"}

    ***참고**: 전원 공급을 위해 전원 어댑터를 사용하는 경우 인터넷 액세스를 위해 이더넷 케이블을 통해 Comet X를 네트워크 장치(예: 라우터)에 연결하세요.*

2. HDMI 케이블을 사용하여 Comet X의 **HDMI IN** 포트를 장치 B에 연결합니다. 이를 통해 비디오 신호 전송이 가능해집니다.

    ![connect3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/connect3.png){class="glboxshadow"}

3. USB 케이블을 사용하여 Comet X의 **USB-C** 포트를 장치 B에 연결합니다. 키보드와 마우스 신호가 정상적으로 전달되도록 HDMI IN 포트와 동일한 채널의 USB-C 포트를 사용하세요.

    ![connect4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/connect4.png){class="glboxshadow"}

4. (선택 사항) Comet X의 **HDMI OUT** 포트를 외부 모니터에 연결하여 디스플레이를 복제합니다(비디오 루프아웃). 자세한 내용은 [로컬 제어](#local-control)를 참조하세요.

5. 연결이 완료되었습니다. 이제 Comet X의 콘솔에 로컬 또는 원격으로 액세스할 수 있습니다.

## 랙 마운팅 {#rack-mounting}

필요에 따라 Comet X를 서버 랙 레일에 장착합니다.

1. 포함된 나사를 사용하여 장착 브래킷을 Comet X에 부착합니다.

    ![install1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/install1.png){class="glboxshadow"}

2. 랙 나사를 사용하여 Comet X를 랙 레일에 고정합니다. **랙 나사는 포함되어 있지 않습니다**.

    ![install2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/install2.png){class="glboxshadow"}

## 로컬 제어 {#local-control}

네트워크, IP 주소 또는 도메인 이름이 필요 없이 물리적 케이블을 통해 직접 장치를 제어합니다.

Comet X에는 HDMI OUT 포트와 2개의 추가 USB 포트가 있어 로컬 문제 해결, 구성 및 OS 설치에 이상적입니다. 플러그 앤 플레이 로컬 하드웨어 제어를 위해 모니터, 마우스, 키보드를 연결하기만 하면 됩니다.

1. Comet X 후면 패널에 있는 **HDMI OUT** 포트를 외부 모니터에 연결하여 디스플레이를 복제합니다(비디오 루프아웃).

    ![local control1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/local_control1.png){class="glboxshadow"}

2. 키보드와 마우스를 Comet X의 전면 패널에 있는 USB 포트에 연결하세요.

    ![local control2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/local_control2.png){class="glboxshadow"}

3. 이제 연결된 제어 대상 장치의 화면을 로컬 모니터로 보면서 로컬 키보드와 마우스로 해당 장치를 제어할 수 있습니다.

## LAN 액세스 {#lan-access}

로컬 네트워크에서 Comet X에 액세스하는 방법에는 도메인 이름 또는 IP 주소를 통한 두 가지 방법이 있습니다.

액세스하기 전에 제어 장치가 Comet X와 동일한 LAN에 있는지 확인하세요.

### 도메인 {#domain}

1. 제어 장치에서 브라우저를 시작합니다. 더 나은 호환성을 위해 Chrome 또는 Edge를 권장합니다.

2. 주소 표시줄에 `glkvm.local`을 입력하세요. GLKVM 로그인 페이지로 이동됩니다. 관리자 비밀번호를 입력하세요.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/local_domain1.png){class="glboxshadow"}

    ***참고**: 처음 액세스할 때 관리자 비밀번호를 설정해야 합니다.*

3. 그런 다음 Comet X의 콘솔에 로컬로 액세스하고 제어 대상 장치에 액세스할 수 있습니다.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/local_domain2.png){class="glboxshadow"}

### IP 주소 {#ip-address}

1. 터치스크린에서 Comet X의 IP 주소를 찾으세요. 이 예에서 Comet X의 IP 주소는 `192.168.8.197`입니다.

2. 브라우저를 실행하고 주소 표시줄에 해당 IP를 입력하세요. GLKVM 로그인 페이지로 이동됩니다. 관리자 비밀번호를 입력하세요.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/local_ip1.png){class="glboxshadow"}

    ***참고**: 처음 액세스할 때 관리자 비밀번호를 설정해야 합니다.*

3. 그런 다음 Comet X의 콘솔에 로컬로 액세스하고 제어 대상 장치에 액세스할 수 있습니다.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/local_ip2.png){class="glboxshadow"}

## 원격 액세스 {#remote-access}

Comet X에 원격으로 액세스하는 방법에는 클라우드 서비스, GLKVM 앱, Tailscale 및 ZeroTier 등 여러 가지 방법이 있습니다.

### 클라우드 서비스 {#cloud-service}

1. 장치를 KVM Cloud에 연결합니다. 이 작업은 로컬 네트워크에서 수행되어야 합니다.

    KVM을 클라우드에 연결하는 방법에는 일반 연결 또는 동적 코드 연결의 두 가지가 있습니다. 여기서는 일반 연결을 예로 들어보겠습니다. 동적 코드 연결을 선호하는 경우 [여기](../../tutorials/how_to_bind_kvm_to_the_cloud_via_dynamic_code.md){target="_blank"}를 클릭하여 자세한 내용을 확인하세요.

    먼저, 로컬에서 Comet X에 액세스하고 오른쪽 상단에 있는 **Cloud Service**로 이동하세요. **Bind To KVMCloud**를 클릭합니다.

    ![bind to cloud](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/bind_to_cloud.png){class="glboxshadow"}

    로그인 페이지로 리디렉션됩니다. GL.iNet 클라우드 계정으로 로그인하세요.

    ![cloud bind device1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/cloud_bind1.png){class="glboxshadow"}

    다음으로 장치 정보를 확인하고 **Bind**를 클릭하세요.

    ![cloud bind device2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/cloud_bind2.png){class="glboxshadow"}

    잠시 기다리세요. Comet X는 계정에 연결됩니다. **Done**을 클릭합니다.

    ![cloud bind device success](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/cloud_bind_success.png){class="glboxshadow"}

2. 클라우드 서비스를 통한 원격 액세스.

    **Done**을 클릭하면 도메인이 `glkvm.com`인 사이트로 리디렉션되어 장치를 볼 수 있습니다.

    ![cloud devices list](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/cloud_devices.png){class="glboxshadow"}

    ***팁**: 리디렉션되지 않으면 주소 표시줄에 `glkvm.com`을 수동으로 입력하고 GL.iNet 계정에 로그인하세요. 로그인하면 장치가 계정에 연결되어 있는 것을 볼 수 있습니다.*

    원격으로 접속하려는 장치를 클릭하세요.

    ![cloud access](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/cloud_access.png){class="glboxshadow"}

    새로운 웹페이지가 열립니다. 로그인하려면 관리자 비밀번호를 입력하세요.

    ![cloud access1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/cloud_access1.png){class="glboxshadow"}

    그러면 클라우드를 통해 원격으로 Comet X와 제어 대상 장치에 액세스할 수 있습니다.

    ![cloud access2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/cloud_access2.png){class="glboxshadow"}

### GLKVM 앱 {#glkvm-app}

1. 제어 장치에 [GLKVM 앱](https://www.gl-inet.com/app-rm/){target="_blank"}을 설치하세요.

2. GL.iNet 계정으로 로그인하세요.

    ![log in](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/app_login.jpg){class="glboxshadow"}

    계정이 없으면 먼저 가입한 후 로그인하세요.

    ![sign up](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/app_signup.png){class="glboxshadow"}

3. 장치를 연결합니다.

    로그인 후 페이지는 다음과 같이 표시됩니다. **Add Device**를 클릭합니다.

    ![add device](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/app_add_device.png){class="glboxshadow"}

    자동 검색, S/N 코드, 동적 연결 코드의 세 가지 방법으로 장치를 연결할 수 있습니다.

    ??? "Auto Discover"

        이 작업은 로컬 네트워크에서 수행되어야 합니다. 제어 장치가 Comet X와 동일한 LAN에 있는지 확인하고 KVM 장치 ID를 준비하세요.

        **Auto Discover**를 클릭합니다. 검색이 시작됩니다.

        ![auto discover 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/auto_discover1.png){class="glboxshadow"}

        KVM을 찾아 **Device ID**를 입력하여 계정에 연결하세요.

        ![auto discover 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/auto_discover2.png){class="glboxshadow"}

        ![auto discover 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/auto_discover3.png){class="glboxshadow"}

    ??? "S/N Code"

        이는 KVM이 감지되지 않거나 동일한 LAN에 없지만 일련 번호(S/N)가 있는 시나리오에 적용됩니다.

        **S/N Code**를 클릭합니다. 팝업 창에서 장치 이름을 설정하고 KVM 장치 하단에 인쇄된 S/N을 입력하세요.

        ![sn code](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/add_sncode.png){class="glboxshadow"}

    ??? "Dynamic Binding Code"

        이 작업은 로컬 네트워크에서 수행되어야 합니다. 제어 장치가 Comet X와 동일한 LAN에 있는지 확인하세요.

        1. 도메인 또는 IP 주소를 사용하여 로컬로 KVM에 로그인합니다. 자세한 내용을 보려면 [여기](#lan-access)를 클릭하세요.

        2. 오른쪽 상단의 **Cloud Service**로 이동한 후 **Bind With Code**를 클릭합니다.

            ![bind with code 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/bind_with_code1.png){class="glboxshadow"}

        3. 장치 연결을 위해 60초 동안 유효한 8자리 동적 코드를 무작위로 생성합니다. 코드를 클릭하여 복사하세요.

            ![bind with code 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/bind_with_code2.png){class="glboxshadow"}

        4. GLKVM 앱으로 돌아가서 동적 연결 코드를 입력하고 **Bind**를 클릭하세요.

            ![dynamic code](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/bind_with_code3.png){class="glboxshadow"}

4. GLKVM 앱을 통한 원격 액세스.

    KVM 장치가 계정에 연결되면 앱에 "Online"이 표시됩니다.

    ![app device online](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/app_devices.png){class="glboxshadow"}

    KVM 장치를 클릭하세요. 새 창이 열리고 연결이 시작됩니다.

    ![app connecting](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/app_connecting.png){class="glboxshadow"}

    연결되면 관리자 비밀번호를 입력하여 장치에 로그인하세요.

    ![app access1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/app_access1.png){class="glboxshadow"}

    그런 다음 KVM 장치에 액세스하고 이를 통해 제어 대상 장치에 액세스할 수 있습니다.

    ![app access2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/quick_setup/app_access2.png){class="glboxshadow"}

### Tailscale {#tailscale}

Comet X는 Tailscale과 통합되어 Tailscale 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

콘솔에서 **Apps Center** -> **Tailscale**로 이동하여 이를 활성화하고 Comet X를 Tailscale 계정에 연결합니다.

다음으로, 제어 장치를 동일한 계정에 연결하세요. 그러면 GLKVM 앱을 설치하지 않고도 제어 장치의 웹 브라우저에 Comet X의 **Tailscale 가상 IP 주소**를 입력하여 Comet X에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

### ZeroTier {#zerotier}

Comet X는 ZeroTier와 통합되어 ZeroTier 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

콘솔에서 **Apps Center** -> **ZeroTier**로 이동하여 활성화합니다.

그런 다음 Comet X와 제어 장치를 모두 동일한 ZeroTier 네트워크(16자리 영숫자 네트워크 ID 사용)에 연결한 다음 GLKVM 앱을 설치하지 않고도 제어 장치의 웹 브라우저에 Comet X의 **ZeroTier IP 주소**를 입력하여 Comet X에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

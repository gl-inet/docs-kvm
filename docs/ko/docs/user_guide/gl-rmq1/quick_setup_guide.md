# Comet Q (GL-RMQ1) 빠른 설정 {#comet-q-gl-rmq1-quick-setup}

이 비디오를 시청하거나 아래 단계에 따라 Comet Q를 설정하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/6-f-XFkgYoU" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 장치 연결 {#connect-devices}

이 설명서에서 장치 A는 제어 장치, 장치 B는 제어 대상 장치를 의미합니다.

![connect 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/quick_setup/connect1.png){class="glboxshadow"}

1. Comet Q의 Type-C 케이블을 장치 B의 Type-C 포트에 연결합니다.

    ![connect 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/quick_setup/connect2.png){class="glboxshadow"}

2. 장치 B가 스마트폰이나 태블릿처럼 터치스크린이 있는 모바일 장치라면 먼저 접근성 제어를 활성화하세요. 그러면 Comet Q로 장치 B의 터치스크린을 조작할 수 있습니다.

    - iOS: **Settings** > **Accessibility** > **Touch** > **AssistiveTouch** 활성화.

    - Android: 설정에서 **Mouse** 또는 **Accessibility**를 검색하세요. 메뉴 경로는 장치 브랜드 및 모델에 따라 다릅니다.

    ![connect 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/quick_setup/connect3.png){class="glboxshadow" width="600"}

3. 화면의 지시에 따라 초기 설정을 완료합니다. 자세한 내용은 [터치스크린 안내](../gl-rmq1/product_overview.md#touchscreen)를 참조하세요.

    ![connect 4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/quick_setup/connect4.png){class="glboxshadow"}

## 로컬 액세스 {#local-access}

로컬 네트워크에서 Comet Q에 액세스하는 방법에는 도메인 이름 또는 IP 주소를 통한 두 가지 방법이 있습니다.

액세스하기 전에 제어 장치가 Comet Q와 동일한 LAN에 있는지 확인하세요.

### 도메인 {#domain}

1. 제어 장치에서 브라우저를 시작합니다. 더 나은 호환성을 위해 Chrome 또는 Edge를 권장합니다.

2. 주소 표시줄에 `glkvm.local`을 입력하세요. GLKVM 로그인 페이지로 이동됩니다. 관리자 비밀번호를 입력하세요.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

    **참고**: 처음 액세스할 때 관리자 비밀번호를 설정해야 합니다.

3. 그런 다음 Comet Q의 콘솔에 로컬로 액세스하고 제어 대상 장치에 액세스할 수 있습니다.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_2.jpg){class="glboxshadow"}

### IP 주소 {#ip-address}

1. Comet Q를 Wi-Fi 네트워크에 연결하고 터치스크린에서 IP 주소를 찾습니다. 이 예에서 Comet Q의 IP 주소는 `192.168.8.197`입니다.

2. 브라우저를 실행하고 주소 표시줄에 해당 IP를 입력하세요. GLKVM 로그인 페이지로 이동됩니다. 관리자 비밀번호를 입력하세요.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_1.jpg){class="glboxshadow"}

    **참고**: 처음 액세스할 때 관리자 비밀번호를 설정해야 합니다.

3. 그런 다음 Comet Q의 콘솔에 로컬로 액세스하고 제어 대상 장치에 액세스할 수 있습니다.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_2.jpg){class="glboxshadow"}

## 원격 액세스 {#remote-access}

Comet Q에 원격으로 액세스하는 방법에는 클라우드 서비스, GLKVM 앱, Tailscale 및 ZeroTier 등 여러 가지 방법이 있습니다.

### 클라우드 서비스 {#cloud-service}

1. 장치를 KVM Cloud에 연결합니다. 이 작업은 로컬 네트워크에서 수행되어야 합니다.

    KVM을 클라우드에 연결하는 방법에는 일반 연결 또는 동적 코드 연결의 두 가지가 있습니다. 여기서는 일반 연결을 예로 들어보겠습니다. 동적 코드 연결을 선호하는 경우 [여기](../../tutorials/how_to_bind_kvm_to_the_cloud_via_dynamic_code.md){target="_blank"}를 클릭하여 자세한 내용을 확인하세요.

    먼저, 로컬에서 Comet Q에 액세스하고 오른쪽 상단에 있는 **Cloud Service**로 이동하세요. **Bind To Cloud**를 클릭합니다.

    ![bind to cloud](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_to_cloud.png){class="glboxshadow"}

    로그인 페이지로 리디렉션됩니다. GL.iNet 클라우드 계정으로 로그인하세요.

    ![bind device login](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_1.png){class="glboxshadow"}

    다음으로 장치 정보를 확인하고 **Bind**를 클릭하세요.

    ![bind device confirm](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_2.png){class="glboxshadow"}

    잠시 기다리면 Comet Q가 계정에 성공적으로 연결됩니다. **Done**을 클릭합니다.

    ![bind device success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_3.png){class="glboxshadow"}

2. 클라우드 서비스를 통한 원격 액세스.

    브라우저를 열고(예: Google Chrome 사용) 주소 표시줄에 `glkvm.com`을 입력하세요. 로그인 페이지가 나타나면 GL.iNet 계정으로 로그인하세요.

    ![remote access login](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_1.png){class="glboxshadow"}

    로그인하면 계정에 연결된 장치가 표시됩니다. 원격으로 접속하려는 장치를 클릭하세요.

    ![remote access select device](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_2.jpg){class="glboxshadow"}

    새로 열린 웹페이지에서 관리자 비밀번호를 입력하여 로그인하세요.

    ![remote access admin](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_3.png){class="glboxshadow"}

    그러면 앱을 설치하지 않고도 클라우드를 통해 Comet Q와 제어 대상 장치에 원격으로 액세스할 수 있습니다.

    ![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_4.png){class="glboxshadow"}

### GLKVM 앱 {#glkvm-app}

1. 제어 장치에 [GLKVM 앱](https://www.gl-inet.com/app-rm/){target="_blank"}을 설치하세요.

2. GL.iNet 계정으로 로그인하세요.

    ![log in](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_login.jpg){class="glboxshadow"}

    계정이 없으면 먼저 가입한 후 로그인하세요.

    ![sign up](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_signup.png){class="glboxshadow"}

3. 장치를 연결합니다.

    로그인 후 페이지는 다음과 같이 표시됩니다. **Add Device**를 클릭합니다.

    ![add device](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device.png){class="glboxshadow"}

    자동 검색, S/N 코드, 동적 연결 코드의 세 가지 방법으로 장치를 연결할 수 있습니다.

    ??? "Auto Discover"

        이 작업은 로컬 네트워크에서 수행되어야 합니다. 제어 장치가 Comet Q와 동일한 LAN에 있는지 확인하세요.

        **Auto Discover**를 클릭합니다. 자동으로 검색이 시작됩니다.

        ![auto discover 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_1.png){class="glboxshadow"}

        KVM을 찾아 Device ID를 입력하여 계정에 연결하세요.

        ![auto discover 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_2.png){class="glboxshadow"}

    ??? "S/N Code"

        이는 KVM이 감지되지 않거나 동일한 LAN에 없지만 일련 번호(S/N)가 있는 시나리오에 적용됩니다.

        **S/N Code**를 클릭합니다. 팝업 창에서 장치 이름을 지정하고 KVM 장치 하단 라벨에 인쇄된 S/N을 입력하세요.

        ![sn code](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_sn_code.png){class="glboxshadow"}

    ??? "Dynamic Binding Code"

        이 작업은 로컬 네트워크에서 수행되어야 합니다. 제어 장치가 Comet Q와 동일한 LAN에 있는지 확인하세요.

        1. 도메인 또는 IP 주소를 사용하여 로컬로 KVM에 로그인합니다. 자세한 내용을 보려면 [여기](../../faq/local_access_via_browser.md)를 클릭하세요.

        2. 오른쪽 상단의 **Cloud Service**로 이동한 후 **Bind With Code**를 클릭합니다.

            ![bind with code 1](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_1.png){class="glboxshadow"}

        3. 장치 연결을 위해 60초 동안 유효한 8자리 동적 코드를 무작위로 생성합니다. 코드를 클릭하여 복사하세요.

            ![bind with code 2](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_2.png){class="glboxshadow"}

        4. GLKVM 앱으로 돌아가서 동적 연결 코드를 입력하고 **Bind**를 클릭하세요.

            ![dynamic code](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_dynamic_code.png){class="glboxshadow"}

4. GLKVM 앱을 통한 원격 액세스.

    KVM 장치가 계정에 연결되면 앱에 "Online"이 표시됩니다.

    ![device online](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/device_online.png){class="glboxshadow"}

    KVM 장치를 클릭하세요. 새 창이 열리고 연결이 시작됩니다.

    ![connecting](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connecting.png){class="glboxshadow"}

    연결되면 관리자 비밀번호를 입력하여 장치에 로그인하세요.

    ![connected log in](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_login.png){class="glboxshadow"}

    그런 다음 KVM 장치에 액세스하고 이를 통해 제어 대상 장치에 액세스할 수 있습니다.

    ![connected access](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_access.png){class="glboxshadow"}

### Tailscale {#tailscale}

Comet Q는 Tailscale과 통합되어 Tailscale 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

콘솔에서 **Apps Center** -> **Tailscale**로 이동하여 이를 활성화하고 Comet Q를 Tailscale 계정에 연결합니다.

다음으로, 제어 장치를 동일한 계정에 연결하세요. 그러면 GLKVM 앱을 설치하지 않고도 제어 장치의 웹 브라우저에 Comet Q의 **Tailscale 가상 IP 주소**를 입력하여 Comet Q에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

### ZeroTier {#zerotier}

Comet Q는 ZeroTier와 통합되어 ZeroTier 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

콘솔에서 **Apps Center** -> **ZeroTier**로 이동하여 활성화합니다.

그런 다음 Comet Q와 제어 장치를 모두 동일한 ZeroTier 네트워크(16자리 영숫자 네트워크 ID 사용)에 연결하면 GLKVM 앱을 설치하지 않고도 제어 장치의 웹 브라우저에 Comet Q의 **ZeroTier IP 주소**를 입력하여 Comet Q에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

### NetBird {#netbird}

Comet Q는 NetBird를 통합하여 NetBird 가상 네트워크를 통해 원격으로 액세스할 수 있습니다. 이 기능은 Comet Q의 펌웨어 v1.10.1에서 도입되었습니다.

콘솔에서 **Apps Center** -> **NetBird**로 이동하여 이를 활성화하고 Comet Q를 NetBird 계정에 연결합니다.

다음으로, 제어 장치를 동일한 계정에 연결하세요. 그러면 GLKVM 앱을 설치하지 않고도 제어 장치의 웹 브라우저에 Comet Q의 **NetBird 가상 IP 주소**를 입력하여 Comet Q에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_netbird.md){target="_blank"}를 참조하세요.

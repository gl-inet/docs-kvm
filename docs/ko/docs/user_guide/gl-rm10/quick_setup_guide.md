# Comet Pro (GL-RM10) 빠른 설정 {#comet-pro-gl-rm10-quick-setup}

다음 동영상을 시청하거나 아래 단계에 따라 Comet Pro를 설정하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/onxj5EEf9Ys" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 장치 연결 {#connect-devices}

이 문서에서는 제어 장치를 장치 A, 제어 대상 장치를 장치 B라고 합니다.

![connect devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/quick_setup/connect-devices.png){class="glboxshadow"}

1. Comet Pro를 전원에 연결하세요.

    ![power on](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/quick_setup/01-power-on.png){class="glboxshadow"}

2. HDMI 케이블로 Comet Pro의 HD IN 포트를 장치 B의 HD OUT 포트에 연결하세요. 필요한 경우 다른 HD 케이블을 사용하여 Comet Pro의 HD OUT 포트를 외부 모니터에 연결하세요.

    ![Connect the HD cable](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/quick_setup/02-hd-cable.png){class="glboxshadow"}

3. USB 케이블로 Comet Pro의 USB Type-C 포트를 장치 B의 USB 포트에 연결하세요.

    ![Connect the USB cable](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/quick_setup/03-usb-cable.png){class="glboxshadow"}

4. Ethernet 케이블 또는 Wi-Fi를 통해 Comet Pro를 네트워크에 연결하세요.

    - Ethernet: Comet Pro의 Ethernet 포트를 네트워크에 연결하세요.

        ![Connect via ethernet](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/quick_setup/04-ethernet.png){class="glboxshadow"}

    - Wi-Fi: 터치스크린에서 왼쪽으로 밀고 Comet Pro를 기존 Wi-Fi 네트워크에 연결하세요(2.4G/5G 지원).

        ![Connect via wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/quick_setup/04-wifi.png){class="glboxshadow"}

5. 장치 연결이 완료되었습니다. 이제 로컬 또는 원격으로 Comet Pro의 콘솔에 액세스할 수 있습니다.

## 로컬 액세스 {#local-access}

로컬 네트워크에서 Comet Pro에 액세스하는 방법은 도메인 이름 또는 IP 주소를 사용하는 두 가지입니다.

액세스하기 전에 제어 장치가 Comet Pro와 동일한 LAN에 연결되어 있는지 확인하세요.

### 도메인 {#domain}

1. 제어 장치에서 브라우저를 실행하세요. 호환성을 높이려면 Chrome 또는 Edge를 권장합니다.

2. 주소 표시줄에 `glkvm.local`을 입력하세요. GLKVM 로그인 페이지로 이동하면 관리자 암호를 입력하세요.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

    **참고**: 처음 액세스할 때 관리자 암호를 설정해야 합니다.

3. 이제 Comet Pro의 콘솔에 로컬로 액세스하여 제어 대상 장치에 액세스할 수 있습니다.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_2.jpg){class="glboxshadow"}

### IP 주소 {#ip-address}

1. 터치스크린에서 Comet Pro의 IP 주소를 확인하세요. 이 예에서 Comet Pro의 IP 주소는 `192.168.8.197`입니다.

2. 브라우저를 실행하고 주소 표시줄에 이 IP 주소를 입력하세요. GLKVM 로그인 페이지로 이동하면 관리자 암호를 입력하세요.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_1.jpg){class="glboxshadow"}

    **참고**: 처음 액세스할 때 관리자 암호를 설정해야 합니다.

3. 이제 Comet Pro의 콘솔에 로컬로 액세스하여 제어 대상 장치에 액세스할 수 있습니다.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_2.jpg){class="glboxshadow"}

## 원격 액세스 {#remote-access}

Comet Pro에 원격으로 액세스하는 방법은 클라우드 서비스, GLKVM 앱, Tailscale, ZeroTier 및 NetBird 등 여러 가지가 있습니다.

### 클라우드 서비스 {#cloud-service}

1. 장치를 KVM Cloud에 연결하세요. 이 작업은 로컬 네트워크에서 수행해야 합니다.

    KVM을 클라우드 계정에 연결하는 방법은 일반 연결과 동적 코드 연결 두 가지입니다. 여기서는 일반 연결을 예로 설명합니다. 동적 코드 연결을 사용하려면 [여기](../../tutorials/how_to_bind_kvm_to_the_cloud_via_dynamic_code.md){target="_blank"}를 클릭하세요.

    먼저 Comet Pro에 로컬로 액세스하고 오른쪽 위의 **Cloud Service**로 이동하세요. **Bind To Cloud**를 클릭하세요.

    ![bind to cloud](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_to_cloud.png){class="glboxshadow"}

    로그인 페이지로 이동하면 GL.iNet 클라우드 계정으로 로그인하세요.

    ![bind device login](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_1.png){class="glboxshadow"}

    그런 다음 장치 정보를 확인하고 **Bind**를 클릭하세요.

    ![bind device confirm](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_2.png){class="glboxshadow"}

    잠시 기다리면 Comet Pro가 계정에 연결됩니다. **Done**을 클릭하세요.

    ![bind device success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_3.png){class="glboxshadow"}

2. 클라우드 서비스를 통해 원격으로 액세스하세요.

    브라우저(예: Google Chrome)를 열고 주소 표시줄에 `glkvm.com`을 입력하세요. 로그인 페이지가 표시되면 GL.iNet 계정으로 로그인하세요.

    ![remote access login](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_1.png){class="glboxshadow"}

    로그인하면 계정에 연결된 장치가 표시됩니다. 원격으로 액세스할 장치를 클릭하세요.

    ![remote access select device](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_2.jpg){class="glboxshadow"}

    새로 열린 웹 페이지에서 관리자 암호를 입력하여 로그인하세요.

    ![remote access admin](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_3.png){class="glboxshadow"}

    이제 앱을 설치하지 않고 클라우드를 통해 Comet Pro와 제어 대상 장치에 원격으로 액세스할 수 있습니다.

    ![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_4.png){class="glboxshadow"}

### GLKVM 앱 {#glkvm-app}

1. 제어 장치에 [GLKVM 앱](https://www.gl-inet.com/app-rm/){target="_blank"}을 설치하세요.

2. GL.iNet 계정으로 로그인하세요.

    ![log in](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_login.jpg){class="glboxshadow"}

    계정이 없으면 먼저 가입한 후 로그인하세요.

    ![sign up](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_signup.png){class="glboxshadow"}

3. 장치를 연결하세요.

    로그인하면 다음과 같은 페이지가 표시됩니다. **Add Device**를 클릭하세요.

    ![add device](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device.png){class="glboxshadow"}

    Auto Discover, S/N Code 및 Dynamic Binding Code의 세 가지 방법으로 장치를 연결할 수 있습니다.

    ??? "Auto Discover"

        이 작업은 로컬 네트워크에서 수행해야 합니다. 제어 장치가 Comet Pro와 동일한 LAN에 있는지 확인하세요.

        **Auto Discover**를 클릭하면 자동 검색이 시작됩니다.

        ![auto discover 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_1.png){class="glboxshadow"}

        KVM을 찾아 Device ID를 입력하여 계정에 연결하세요.

        ![auto discover 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_2.png){class="glboxshadow"}

    ??? "S/N Code"

        KVM이 검색되지 않거나 동일한 LAN에 없지만 시리얼 번호(S/N)를 알고 있는 경우에 사용합니다.

        **S/N Code**를 클릭하세요. 팝업 창에서 장치 이름을 지정하고 KVM 장치 하단 라벨에 표시된 S/N을 입력하세요.

        ![sn code](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_sn_code.png){class="glboxshadow"}

    ??? "Dynamic Binding Code"

        이 작업은 로컬 네트워크에서 수행해야 합니다. 제어 장치가 Comet Pro와 동일한 LAN에 있는지 확인하세요.

        1. 도메인 또는 IP 주소를 사용하여 KVM에 로컬로 로그인하세요. 자세한 내용은 [여기](../../faq/local_access_via_browser.md)를 클릭하세요.

        2. 오른쪽 위의 **Cloud Service**로 이동하고 **Bind With Code**를 클릭하세요.

            ![bind with code 1](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_1.png){class="glboxshadow"}

        3. 장치 연결을 위한 8자리 동적 코드가 무작위로 생성됩니다. 코드는 60초 동안 유효합니다. 코드를 클릭하여 복사하세요.

            ![bind with code 2](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_2.png){class="glboxshadow"}

        4. GLKVM 앱으로 돌아가 동적 연결 코드를 입력하고 **Bind**를 클릭하세요.

            ![dynamic code](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_dynamic_code.png){class="glboxshadow"}

4. GLKVM 앱을 통해 원격으로 액세스하세요.

    KVM 장치가 계정에 연결되면 앱에 "Online"으로 표시됩니다.

    ![device online](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/device_online.png){class="glboxshadow"}

    KVM 장치를 클릭하세요. 새 창이 열리고 연결이 시작됩니다.

    ![connecting](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connecting.png){class="glboxshadow"}

    연결되면 관리자 암호를 입력하여 장치에 로그인하세요.

    ![connected log in](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_login.png){class="glboxshadow"}

    이제 KVM 장치에 액세스할 수 있으며, 이를 통해 제어 대상 장치에 액세스할 수 있습니다.

    ![connected access](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_access.png){class="glboxshadow"}

### Tailscale {#tailscale}

Comet Pro는 Tailscale을 통합하여 Tailscale 가상 네트워크를 통해 원격 액세스를 지원합니다.

콘솔에서 **Apps Center** -> **Tailscale**로 이동하여 기능을 활성화하고 Comet Pro를 Tailscale 계정에 연결하세요.

그런 다음 제어 장치를 동일한 계정에 연결하세요. 제어 장치의 웹 브라우저에서 Comet Pro의 **Tailscale 가상 IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고 Comet Pro에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

### ZeroTier {#zerotier}

Comet Pro는 ZeroTier를 통합하여 ZeroTier 가상 네트워크를 통해 원격 액세스를 지원합니다.

콘솔에서 **Apps Center** -> **ZeroTier**로 이동하여 기능을 활성화하세요.

그런 다음 Comet Pro와 제어 장치를 동일한 ZeroTier 네트워크(16자리 영숫자 네트워크 ID 사용)에 연결하세요. 제어 장치의 웹 브라우저에서 Comet Pro의 **ZeroTier IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고 Comet Pro에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

### NetBird {#netbird}

Comet Pro는 NetBird를 통합하여 NetBird 가상 네트워크를 통해 원격 액세스를 지원합니다.

콘솔에서 **Apps Center** -> **NetBird**로 이동하여 기능을 활성화하고 Comet Pro를 NetBird 계정에 연결하세요.

그런 다음 제어 장치를 동일한 계정에 연결하세요. 제어 장치의 웹 브라우저에서 Comet Pro의 **NetBird 가상 IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고 Comet Pro에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_netbird.md){target="_blank"}를 참조하세요.

# Comet 5G (GL-RM10RC) 빠른 설정 {#comet-5g-gl-rm10rc-quick-setup}

다음 동영상을 시청하거나 아래 단계에 따라 Comet 5G를 설정하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/whAUMBcIIZs" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 장치 연결 {#connect-devices}

이 문서에서는 제어 장치를 장치 A, 제어 대상 장치를 장치 B라고 합니다.

![connect devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/quick_setup/connect_device.png){class="glboxshadow"}

1. Comet 5G에 SIM 카드를 삽입하고 전원을 켭니다.

    ![insert sim power on](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/quick_setup/01-insert-sim-power-on.jpg){class="glboxshadow"}

2. Comet 5G의 HDMI IN 포트를 장치 B의 HDMI 포트에 연결합니다. 필요한 경우 다른 HDMI 케이블로 Comet 5G의 HDMI OUT 포트를 외부 모니터에 연결합니다.

    ![Connect the HDMI cable](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/quick_setup/02-hdmi-cable.jpg){class="glboxshadow"}

3. USB-C 케이블을 사용하여 Comet 5G의 Type-C 포트를 장치 B의 Type-C 인터페이스에 연결합니다.

    ![Connect the USB cable](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/quick_setup/03-usb-cable.jpg){class="glboxshadow"}

4. Comet 5G를 네트워크 소스에 연결합니다.

    - 5G: SIM 카드가 삽입되어 있으면 시스템 시작 시 5G 연결이 자동으로 설정됩니다.

    - Wi-Fi: 터치스크린을 왼쪽으로 밀고 Comet 5G를 기존 Wi-Fi 네트워크에 연결합니다(2.4G 및 5G 지원).

        ![Connect via wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/quick_setup/04-network-wifi.png){class="glboxshadow"}

    - Ethernet: Comet 5G의 이더넷 포트를 네트워크 소스에 연결합니다.

        ![Connect via ethernet](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/quick_setup/04-network-ethernet.png){class="glboxshadow"}

    !!! Note
        연결 우선순위는 **Ethernet** > **Wi-Fi** > **5G**입니다. WAN 네트워크 감지 및 장애 조치의 전체 동작 방식은 [**여기**](../../faq/wan_network_detection_and_failover_logic_of_comet5g.md)를 참조하세요.

5. 장치 연결이 완료되었습니다. 이제 근거리 제어, 로컬 액세스 또는 원격 액세스를 통해 Comet 5G 콘솔에 액세스할 수 있습니다.

## 근거리 제어 {#nearby-control}

근거리 제어는 Comet 5G 가까이에서 빠르게 설정하고 관리할 때 적합합니다.

터치스크린에서 Wi-Fi 네트워크 모드를 **AP Mode**로 전환하면 고유한 Wi-Fi SSID가 생성되고 네트워크 정보가 화면에 표시됩니다.

![nearby access](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/quick_setup/nearby_access1.png){class="glboxshadow gl-80-desktop"}

장치를 이 Wi-Fi SSID에 연결한 다음 웹 브라우저에서 기본 IP 주소(192.168.8.1)로 Comet 5G 콘솔에 액세스합니다.

![nearby access](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/quick_setup/nearby_access2.png){class="glboxshadow"}

## 로컬 액세스 {#local-access}

로컬 네트워크에서 Comet 5G에 액세스하는 방법은 도메인 이름과 IP 주소를 사용하는 두 가지입니다.

액세스하기 전에 제어 장치가 Comet 5G와 동일한 LAN에 있는지 확인하세요.

### 도메인 {#domain}

1. 제어 장치에서 브라우저를 실행합니다. 호환성을 높이려면 Chrome 또는 Edge를 권장합니다.

2. 주소 표시줄에 `glkvm.local`을 입력합니다. GLKVM 로그인 페이지로 이동하면 관리자 암호를 입력합니다.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

    **참고**: 처음 액세스할 때 관리자 암호를 설정해야 합니다.

3. 이제 Comet 5G 콘솔에 로컬로 액세스하여 제어 대상 장치에 액세스할 수 있습니다.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_2.jpg){class="glboxshadow"}

### IP 주소 {#ip-address}

1. 터치스크린에서 Comet 5G의 IP 주소를 확인합니다. 이 예에서 Comet 5G의 IP 주소는 `192.168.8.197`입니다.

2. 브라우저를 실행하고 주소 표시줄에 이 IP 주소를 입력합니다. GLKVM 로그인 페이지로 이동하면 관리자 암호를 입력합니다.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_1.jpg){class="glboxshadow"}

    **참고**: 처음 액세스할 때 관리자 암호를 설정해야 합니다.

3. 이제 Comet 5G 콘솔에 로컬로 액세스하여 제어 대상 장치에 액세스할 수 있습니다.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_2.jpg){class="glboxshadow"}

## 원격 액세스 {#remote-access}

Comet 5G에 원격으로 액세스하는 방법은 클라우드 서비스, GLKVM 앱, Tailscale, ZeroTier, NetBird 등 여러 가지가 있습니다.

### 클라우드 서비스 {#cloud-service}

1. 장치를 KVM Cloud에 연결합니다. 이 작업은 로컬 네트워크에서 수행해야 합니다.

    KVM을 클라우드 계정에 연결하는 방법은 일반 연결과 동적 코드 연결 두 가지입니다. 여기서는 일반 연결을 예로 설명합니다. 동적 코드 연결을 사용하려면 자세한 내용을 [여기](../../tutorials/how_to_bind_kvm_to_the_cloud_via_dynamic_code.md){target="_blank"}에서 확인하세요.

    먼저 Comet 5G에 로컬로 액세스하고 오른쪽 위의 **Cloud Service**로 이동합니다. **Bind To Cloud**를 클릭합니다.

    ![bind to cloud](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_to_cloud.png){class="glboxshadow"}

    로그인 페이지로 이동하면 GL.iNet 클라우드 계정으로 로그인합니다.

    ![bind device login](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_1.png){class="glboxshadow"}

    장치 정보를 확인하고 **Bind**를 클릭합니다.

    ![bind device confirm](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_2.png){class="glboxshadow"}

    잠시 기다리면 Comet 5G가 계정에 연결됩니다. **Done**을 클릭합니다.

    ![bind device success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_3.png){class="glboxshadow"}

2. 클라우드 서비스를 통해 원격으로 액세스합니다.

    브라우저(예: Google Chrome)를 열고 주소 표시줄에 `glkvm.com`을 입력합니다. 로그인 페이지가 표시되면 GL.iNet 계정으로 로그인합니다.

    ![remote access login](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_1.png){class="glboxshadow"}

    로그인하면 계정에 연결된 장치가 표시됩니다. 원격으로 액세스할 장치를 클릭합니다.

    ![remote access select device](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_2.jpg){class="glboxshadow"}

    새로 열린 웹 페이지에서 관리자 암호를 입력하여 로그인합니다.

    ![remote access admin](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_3.png){class="glboxshadow"}

    이제 앱을 설치하지 않고 클라우드를 통해 Comet 5G와 제어 대상 장치에 원격으로 액세스할 수 있습니다.

    ![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_4.png){class="glboxshadow"}

### GLKVM 앱 {#glkvm-app}

1. 제어 장치에 [GLKVM 앱](https://www.gl-inet.com/app-rm/){target="_blank"}을 설치합니다.

2. GL.iNet 계정으로 로그인합니다.

    ![log in](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_login.jpg){class="glboxshadow"}

    계정이 없으면 먼저 가입한 후 로그인합니다.

    ![sign up](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_signup.png){class="glboxshadow"}

3. 장치를 연결합니다.

    로그인하면 다음과 같은 페이지가 표시됩니다. **Add Device**를 클릭합니다.

    ![add device](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device.png){class="glboxshadow"}

    Auto Discover, S/N Code, Dynamic Binding Code의 세 가지 방법으로 장치를 연결할 수 있습니다.

    ??? "Auto Discover"

        이 작업은 로컬 네트워크에서 수행해야 합니다. 제어 장치가 Comet 5G와 동일한 LAN에 있는지 확인합니다.

        **Auto Discover**를 클릭하면 자동으로 검색이 시작됩니다.

        ![auto discover 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_1.png){class="glboxshadow"}

        KVM을 찾아 Device ID를 입력하여 계정에 연결합니다.

        ![auto discover 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_2.png){class="glboxshadow"}

    ??? "S/N Code"

        KVM이 검색되지 않거나 동일한 LAN에 있지 않지만 일련 번호(S/N)를 알고 있는 경우에 사용합니다.

        **S/N Code**를 클릭합니다. 팝업 창에서 장치 이름을 지정하고 KVM 장치 하단 라벨에 표시된 S/N을 입력합니다.

        ![sn code](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_sn_code.png){class="glboxshadow"}

    ??? "Dynamic Binding Code"

        이 작업은 로컬 네트워크에서 수행해야 합니다. 제어 장치가 Comet 5G와 동일한 LAN에 있는지 확인합니다.

        1. 도메인 또는 IP 주소를 사용하여 KVM에 로컬로 로그인합니다. 자세한 내용은 [여기](../../faq/local_access_via_browser.md)를 클릭하세요.

        2. 오른쪽 위의 **Cloud Service**로 이동하고 **Bind With Code**를 클릭합니다.

            ![bind with code 1](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_1.png){class="glboxshadow"}

        3. 장치 연결에 사용할 8자리 동적 코드가 무작위로 생성됩니다. 이 코드는 60초 동안 유효합니다. 코드를 클릭하여 복사합니다.

            ![bind with code 2](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_2.png){class="glboxshadow"}

        4. GLKVM 앱으로 돌아가 동적 연결 코드를 입력하고 **Bind**를 클릭합니다.

            ![dynamic code](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_dynamic_code.png){class="glboxshadow"}

4. GLKVM 앱을 통해 원격으로 액세스합니다.

    KVM 장치가 계정에 연결되면 앱에 "Online"으로 표시됩니다.

    ![device online](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/device_online.png){class="glboxshadow"}

    KVM 장치를 클릭하면 새 창이 열리고 연결이 시작됩니다.

    ![connecting](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connecting.png){class="glboxshadow"}

    연결되면 관리자 암호를 입력하여 장치에 로그인합니다.

    ![connected log in](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_login.png){class="glboxshadow"}

    이제 KVM 장치에 액세스하여 제어 대상 장치에 액세스할 수 있습니다.

    ![connected access](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_access.png){class="glboxshadow"}

### Tailscale {#tailscale}

Comet 5G는 Tailscale을 통합하여 Tailscale 가상 네트워크를 통해 원격 액세스를 제공합니다.

콘솔에서 **Apps Center** -> **Tailscale**로 이동하여 활성화하고 Comet 5G를 Tailscale 계정에 연결합니다.

그런 다음 제어 장치를 동일한 계정에 연결합니다. 제어 장치의 웹 브라우저에 Comet 5G의 **Tailscale 가상 IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고도 Comet 5G에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

### ZeroTier {#zerotier}

Comet 5G는 ZeroTier를 통합하여 ZeroTier 가상 네트워크를 통해 원격 액세스를 제공합니다.

콘솔에서 **Apps Center** -> **ZeroTier**로 이동하여 활성화합니다.

Comet 5G와 제어 장치를 동일한 ZeroTier 네트워크(16자리 영숫자 네트워크 ID 사용)에 연결합니다. 그런 다음 제어 장치의 웹 브라우저에 Comet 5G의 **ZeroTier IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고도 Comet 5G에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

### NetBird {#netbird}

Comet 5G는 NetBird를 통합하여 NetBird 가상 네트워크를 통해 원격 액세스를 제공합니다.

콘솔에서 **Apps Center** -> **NetBird**로 이동하여 활성화하고 Comet 5G를 NetBird 계정에 연결합니다.

그런 다음 제어 장치를 동일한 계정에 연결합니다. 제어 장치의 웹 브라우저에 Comet 5G의 **NetBird 가상 IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고도 Comet 5G에 원격으로 액세스할 수 있습니다.

자세한 내용은 [여기](../../faq/remote_access_via_netbird.md){target="_blank"}를 참조하세요.

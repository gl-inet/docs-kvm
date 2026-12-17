# Comet PoE (GL-RM1PE) 빠른 설정 {#comet-poe-gl-rm1pe-quick-setup}

Comet PoE를 설정하려면 이 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/QsPceu7OKco" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 장치 연결 {#connect-devices}

이 가이드에서 장치 A는 제어 장치, 장치 B는 제어 대상 장치를 뜻합니다.

![제어 장치와 제어 대상 장치](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/quick_setup/connect-1.png){class="glboxshadow"}

1. 이더넷 케이블로 Comet PoE를 PoE 스위치에 연결하세요.

    ![이더넷 케이블 연결](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/quick_setup/connect-2.png){class="glboxshadow gl-80-desktop"}

2. HDMI 케이블로 Comet PoE의 HD IN 포트를 장치 B의 HD OUT 포트에 연결하세요.

    ![HDMI 케이블 연결](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/quick_setup/connect-3.png){class="glboxshadow gl-80-desktop"}

3. USB 케이블로 Comet PoE의 USB 포트를 장치 B의 USB 포트에 연결하세요.

    ![USB 케이블 연결](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/quick_setup/connect-4.png){class="glboxshadow gl-80-desktop"}

4. 장치 연결이 완료되었습니다. 이제 Comet PoE 콘솔에 로컬 또는 원격으로 액세스할 수 있습니다.

## 로컬 액세스 {#local-access}

로컬 네트워크에서는 도메인 이름 또는 IP 주소로 Comet PoE에 액세스할 수 있습니다.

액세스하기 전에 제어 장치가 Comet PoE와 같은 LAN에 있는지 확인하세요.

### 도메인 {#domain}

1. 제어 장치에서 브라우저를 여세요. 호환성을 위해 Chrome 또는 Edge를 권장합니다.

2. 주소창에 `glkvm.local`을 입력하세요. GLKVM 로그인 페이지가 열리면 관리자 비밀번호를 입력하세요.

    ![도메인을 통한 로컬 로그인](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

    **참고**: 처음 액세스할 때는 관리자 비밀번호를 설정해야 합니다.

3. 이제 로컬에서 Comet PoE 콘솔을 통해 제어 대상 장치에 액세스할 수 있습니다.

    ![도메인을 통한 로컬 콘솔 화면](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_2.jpg){class="glboxshadow"}

### IP 주소 {#ip-address}

1. 상위 라우터에서 Comet PoE의 IP 주소를 확인하세요.

    예를 들어 Comet PoE가 GL.iNet 라우터 GL-AXT1800의 LAN 포트에 이더넷 케이블로 연결되어 있다고 가정합니다.

    GL-AXT1800의 웹 관리 패널에 로그인한 후 아래와 같이 Client 목록에서 Comet PoE의 IP 주소를 확인하세요.

    ![클라이언트 목록에서 Comet PoE의 IP 주소 확인](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/find_glkvm_ip.png){class="glboxshadow"}

2. 브라우저에서 새 탭을 열고 주소창에 Comet PoE의 IP 주소를 입력하세요. GLKVM 로그인 페이지가 열리면 관리자 비밀번호를 입력하세요.

    ![IP 주소를 통한 로컬 로그인](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_1.jpg){class="glboxshadow"}

    **참고**: 처음 액세스할 때는 관리자 비밀번호를 설정해야 합니다.

3. 이제 로컬에서 Comet PoE 콘솔을 통해 제어 대상 장치에 액세스할 수 있습니다.

    ![IP 주소를 통한 로컬 콘솔 화면](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_2.jpg){class="glboxshadow"}

## 원격 액세스 {#remote-access}

클라우드 서비스, GLKVM 앱, Tailscale, ZeroTier, NetBird를 통해 Comet PoE에 원격으로 액세스할 수 있습니다.

### 클라우드 서비스 {#cloud-service}

1. 장치를 KVM Cloud에 연결하세요. 이 작업은 로컬 네트워크에서 수행해야 합니다.

    KVM 장치를 클라우드에 연결하는 방법에는 일반 연결과 동적 코드 연결이 있습니다. 여기서는 일반 연결을 예로 설명합니다. 동적 코드를 사용하려면 [동적 코드로 연결하는 방법](../../tutorials/how_to_bind_kvm_to_the_cloud_via_dynamic_code.md){target="_blank"}을 참조하세요.

    먼저 Comet PoE에 로컬로 액세스한 후 오른쪽 상단의 **Cloud Service**로 이동하여 **Bind To Cloud**를 클릭하세요.

    ![클라우드에 장치 연결](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_to_cloud.png){class="glboxshadow"}

    로그인 페이지가 열리면 GL.iNet 클라우드 계정으로 로그인하세요.

    ![장치 연결을 위한 클라우드 로그인](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_1.png){class="glboxshadow"}

    다음으로 장치 정보를 확인하고 **Bind**를 클릭하세요.

    ![연결할 장치 정보 확인](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_2.png){class="glboxshadow"}

    잠시 기다리면 장치가 계정에 연결됩니다. **Done**을 클릭하세요.

    ![장치 연결 완료](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_3.png){class="glboxshadow"}

2. 클라우드 서비스를 통해 원격으로 액세스하세요.

    브라우저(예: Google Chrome)를 열고 주소창에 `glkvm.com`을 입력하세요. 로그인 페이지가 표시되면 GL.iNet 계정으로 로그인하세요.

    ![원격 액세스를 위한 클라우드 로그인](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_1.png){class="glboxshadow"}

    로그인하면 계정에 연결된 장치가 표시됩니다. 원격으로 액세스할 장치를 클릭하세요.

    ![원격으로 액세스할 장치 선택](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_2.jpg){class="glboxshadow"}

    새로 열린 웹페이지에서 관리자 비밀번호를 입력하여 로그인하세요.

    ![관리자 비밀번호 입력](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_3.png){class="glboxshadow"}

    이제 앱을 설치하지 않고도 클라우드를 통해 Comet PoE와 제어 대상 장치에 원격으로 액세스할 수 있습니다.

    ![클라우드를 통한 원격 액세스 화면](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_4.png){class="glboxshadow"}

### GLKVM 앱 {#glkvm-app}

1. 제어 장치에 [GLKVM 앱](https://www.gl-inet.com/app-rm/){target="_blank"}을 설치하세요.

2. GL.iNet 계정으로 로그인하세요.

    ![GLKVM 앱 로그인](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_login.jpg){class="glboxshadow"}

    계정이 없다면 먼저 가입한 후 로그인하세요.

    ![GL.iNet 계정 가입](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_signup.png){class="glboxshadow"}

3. 장치를 계정에 연결하세요.

    로그인하면 다음 화면이 표시됩니다. **Add Device**를 클릭하세요.

    ![GLKVM 앱에서 장치 추가](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device.png){class="glboxshadow"}

    장치를 연결하는 방법은 Auto Discover, S/N Code, Dynamic Binding Code의 세 가지입니다.

    ??? "Auto Discover"

        이 작업은 로컬 네트워크에서 수행해야 합니다. 제어 장치가 Comet PoE와 같은 LAN에 있는지 확인하세요.

        **Auto Discover**를 클릭하면 장치 검색이 자동으로 시작됩니다.

        ![자동 검색 시작](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_1.png){class="glboxshadow"}

        KVM 장치를 찾은 다음 Device ID를 입력하여 계정에 연결하세요.

        ![Device ID 입력](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_2.png){class="glboxshadow"}

    ??? "S/N Code"

        KVM 장치가 검색되지 않거나 같은 LAN에 있지 않지만 일련번호(S/N)를 알고 있을 때 이 방법을 사용하세요.

        **S/N Code**를 클릭하세요. 팝업 창에서 장치 이름을 지정하고 KVM 장치 하단 라벨에 인쇄된 S/N을 입력하세요.

        ![일련번호로 장치 연결](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_sn_code.png){class="glboxshadow"}

    ??? "Dynamic Binding Code"

        이 작업은 로컬 네트워크에서 수행해야 합니다. 제어 장치가 Comet PoE와 같은 LAN에 있는지 확인하세요.

        1. 도메인 또는 IP 주소를 사용하여 로컬에서 KVM 장치에 로그인하세요. 자세한 내용은 [브라우저를 통한 로컬 액세스](../../faq/local_access_via_browser.md)를 참조하세요.

        2. 오른쪽 상단의 **Cloud Service**로 이동하여 **Bind With Code**를 클릭하세요.

            ![동적 코드 연결 메뉴](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_1.png){class="glboxshadow"}

        3. 장치 연결에 사용할 8자리 동적 코드가 무작위로 생성됩니다. 코드는 60초 동안 유효합니다. 코드를 클릭하여 복사하세요.

            ![동적 코드 복사](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_2.png){class="glboxshadow"}

        4. GLKVM 앱으로 돌아가 동적 연결 코드를 입력한 후 **Bind**를 클릭하세요.

            ![GLKVM 앱에 동적 코드 입력](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_dynamic_code.png){class="glboxshadow"}

4. GLKVM 앱을 통해 원격으로 액세스하세요.

    KVM 장치가 계정에 연결되면 앱에 "Online"으로 표시됩니다.

    ![장치의 Online 상태](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/device_online.png){class="glboxshadow"}

    KVM 장치를 클릭하세요. 새 창이 열리고 접속이 시작됩니다.

    ![KVM 장치에 접속 중](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connecting.png){class="glboxshadow"}

    접속이 완료되면 관리자 비밀번호를 입력하여 장치에 로그인하세요.

    ![KVM 장치에 관리자 비밀번호로 로그인](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_login.png){class="glboxshadow"}

    이제 KVM 장치를 통해 제어 대상 장치에 액세스할 수 있습니다.

    ![GLKVM 앱의 원격 액세스 화면](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_access.png){class="glboxshadow"}

### Tailscale {#tailscale}

Comet PoE는 Tailscale 연동을 지원하므로 Tailscale 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet PoE 콘솔에서 **Apps Center** -> **Tailscale**로 이동하세요. Tailscale을 활성화한 후 Comet PoE를 Tailscale 계정에 연결하세요.

다음으로 제어 장치를 같은 계정에 연결하세요. 이제 GLKVM 앱을 설치하지 않아도 제어 장치의 웹 브라우저에 Comet PoE의 **Tailscale 가상 IP 주소**를 입력하여 원격으로 액세스할 수 있습니다.

자세한 내용은 [Tailscale을 통한 원격 액세스](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

### ZeroTier {#zerotier}

Comet PoE는 ZeroTier 연동을 지원하므로 ZeroTier 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet PoE 콘솔에서 **Apps Center** -> **ZeroTier**로 이동하여 ZeroTier를 활성화하세요.

다음으로 영문자와 숫자로 이루어진 16자 네트워크 ID를 사용하여 Comet PoE와 제어 장치를 같은 ZeroTier 네트워크에 연결하세요. 이제 GLKVM 앱을 설치하지 않아도 제어 장치의 웹 브라우저에 Comet PoE의 **ZeroTier IP 주소**를 입력하여 원격으로 액세스할 수 있습니다.

자세한 내용은 [ZeroTier를 통한 원격 액세스](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

### NetBird {#netbird}

Comet PoE는 NetBird 연동을 지원하므로 NetBird 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet PoE 콘솔에서 **Apps Center** -> **NetBird**로 이동하세요. NetBird를 활성화한 후 Comet PoE를 NetBird 계정에 연결하세요.

다음으로 제어 장치를 같은 계정에 연결하세요. 이제 GLKVM 앱을 설치하지 않아도 제어 장치의 웹 브라우저에 Comet PoE의 **NetBird 가상 IP 주소**를 입력하여 원격으로 액세스할 수 있습니다.

자세한 내용은 [NetBird를 통한 원격 액세스](../../faq/remote_access_via_netbird.md){target="_blank"}를 참조하세요.

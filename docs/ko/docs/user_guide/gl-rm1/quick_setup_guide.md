# Comet (GL-RM1) V1/V2 빠른 설정 {#comet-gl-rm1-v1v2-quick-setup}

아래 동영상이나 단계별 안내에 따라 Comet을 설정하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/JDgflRaIHw0" title="YouTube 동영상 플레이어" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 장치 연결 {#connect-devices}

이 안내에서 장치 A는 제어 장치, 장치 B는 제어 대상 장치입니다.

![제어 장치 A와 제어 대상 장치 B의 연결 구성](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1/quick_setup/01_device_distinction.jpg){class="glboxshadow"}

1. Comet을 전원에 연결하세요.

    ![Comet 전원 연결](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1/quick_setup/02_power-on.jpg){class="glboxshadow"}

2. HDMI 케이블로 Comet의 HD IN 포트와 장치 B의 HD OUT 포트를 연결하세요.

    ![HDMI 케이블 연결](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1/quick_setup/03_hdmi.jpg){class="glboxshadow"}

3. USB 케이블로 Comet의 USB-Device 포트와 장치 B의 USB 포트를 연결하세요.

    ![USB 케이블 연결](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1/quick_setup/04_usb-cable.jpg){class="glboxshadow"}

4. Comet의 이더넷 포트를 네트워크에 연결하세요.

    ![이더넷 연결](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1/quick_setup/05_ethernet.jpg){class="glboxshadow"}

5. 연결이 완료되면 Comet 콘솔에 로컬 또는 원격으로 액세스할 수 있습니다.

## 로컬 액세스 {#local-access}

로컬 네트워크에서는 도메인 이름이나 IP 주소로 Comet에 액세스할 수 있습니다.

먼저 제어 장치와 Comet이 같은 LAN에 연결되어 있는지 확인하세요.

### 도메인 이름 {#domain}

1. 제어 장치에서 브라우저를 여세요. 호환성을 위해 Chrome 또는 Edge를 권장합니다.

2. 주소 표시줄에 `glkvm.local`을 입력하세요. GLKVM 로그인 페이지가 열리면 관리자 비밀번호를 입력하세요.

    ![도메인으로 접속한 GLKVM 로그인 화면](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

    **참고**: 처음 액세스할 때는 관리자 비밀번호를 설정해야 합니다.

3. 로그인하면 로컬 네트워크에서 Comet 콘솔을 통해 제어 대상 장치에 액세스할 수 있습니다.

    ![도메인으로 접속한 Comet 콘솔](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_2.jpg){class="glboxshadow"}

### IP 주소 {#ip-address}

1. 상위 라우터에서 Comet의 IP 주소를 확인하세요.

    예를 들어, Comet이 이더넷 케이블로 GL.iNet 라우터 GL-AXT1800의 LAN 포트에 연결되어 있다고 가정합니다.

    GL-AXT1800 웹 관리 패널에 로그인한 뒤 아래와 같이 클라이언트 목록에서 Comet의 IP 주소를 확인하세요.

    ![라우터의 클라이언트 목록에서 Comet IP 주소 확인](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/find_glkvm_ip.png){class="glboxshadow"}

2. 브라우저에서 새 탭을 열고 주소 표시줄에 Comet의 IP 주소를 입력하세요. GLKVM 로그인 페이지가 열리면 관리자 비밀번호를 입력하세요.

    ![IP 주소로 접속한 GLKVM 로그인 화면](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_1.jpg){class="glboxshadow"}

    **참고**: 처음 액세스할 때는 관리자 비밀번호를 설정해야 합니다.

3. 로그인하면 로컬 네트워크에서 Comet 콘솔을 통해 제어 대상 장치에 액세스할 수 있습니다.

    ![IP 주소로 접속한 Comet 콘솔](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_2.jpg){class="glboxshadow"}

## 원격 액세스 {#remote-access}

클라우드 서비스, GLKVM 앱, Tailscale, ZeroTier 또는 NetBird를 통해 Comet에 원격으로 액세스할 수 있습니다.

### 클라우드 서비스 {#cloud-service}

1. 로컬 네트워크에서 Comet을 KVM Cloud 계정에 연결하세요.

    KVM 장치를 클라우드 계정에 연결하는 방법에는 일반 연결과 동적 코드 연결이 있습니다. 여기서는 일반 연결을 안내합니다. 다른 방법은 [동적 코드로 KVM을 클라우드에 연결하는 방법](../../tutorials/how_to_bind_kvm_to_the_cloud_via_dynamic_code.md){target="_blank"}을 참조하세요.

    먼저 Comet 콘솔에 로컬로 액세스하세요. 오른쪽 상단의 **Cloud Service**에서 **Bind To Cloud** 버튼을 클릭하세요.

    ![클라우드 연결 버튼](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_to_cloud.png){class="glboxshadow"}

    로그인 페이지가 열리면 GL.iNet 클라우드 계정으로 로그인하세요.

    ![장치 연결을 위한 클라우드 로그인 화면](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_1.png){class="glboxshadow"}

    장치 정보를 확인하고 **Bind**를 클릭하세요.

    ![연결할 장치 정보 확인](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_2.png){class="glboxshadow"}

    잠시 기다렸다가 계정에 장치가 연결되면 **Done** 버튼을 클릭하세요.

    ![클라우드 계정에 장치 연결 완료](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_3.png){class="glboxshadow"}

2. 클라우드 서비스를 통해 원격으로 액세스하세요.

    브라우저(예: Google Chrome)를 열고 주소 표시줄에 `glkvm.com`을 입력하세요. 로그인 페이지가 열리면 GL.iNet 계정으로 로그인하세요.

    ![원격 액세스를 위한 클라우드 로그인 화면](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_1.png){class="glboxshadow"}

    로그인하면 계정에 연결된 장치가 표시됩니다. 원격으로 액세스할 KVM 장치를 클릭하세요.

    ![원격으로 액세스할 KVM 장치 선택](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_2.jpg){class="glboxshadow"}

    새로 열린 페이지에서 관리자 비밀번호를 입력해 로그인하세요.

    ![KVM 장치의 관리자 로그인 화면](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_3.png){class="glboxshadow"}

    이제 앱을 설치하지 않아도 클라우드를 통해 KVM 장치와 제어 대상 장치에 원격으로 액세스할 수 있습니다.

    ![클라우드에서 원격으로 접속한 KVM 콘솔](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_4.png){class="glboxshadow"}

### GLKVM 앱 {#glkvm-app}

1. 제어 장치에 [GLKVM 앱](https://www.gl-inet.com/app-rm/){target="_blank"}을 설치하세요.

2. GL.iNet 계정으로 로그인하세요.

    ![GLKVM 앱 로그인 화면](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_login.jpg){class="glboxshadow"}

    계정이 없으면 먼저 가입한 뒤 로그인하세요.

    ![GLKVM 앱 회원 가입 화면](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_signup.png){class="glboxshadow"}

3. Comet을 계정에 연결하세요.

    로그인하면 아래와 같은 화면이 표시됩니다. **Add Device**를 클릭하세요.

    ![GLKVM 앱의 장치 추가 화면](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device.png){class="glboxshadow"}

    장치를 계정에 연결하는 방법은 **Auto Discover**, **S/N Code**, **Dynamic Binding Code** 세 가지입니다.

    ??? "Auto Discover"

        자동 검색은 로컬 네트워크에서만 사용할 수 있습니다. 제어 장치와 Comet이 같은 LAN에 연결되어 있는지 확인하세요.

        **Auto Discover**를 클릭하면 장치를 자동으로 검색합니다.

        ![GLKVM 앱에서 자동 검색 시작](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_1.png){class="glboxshadow"}

        검색 결과에서 KVM 장치를 찾고 장치 ID를 입력하여 계정에 연결하세요.

        ![검색된 장치의 ID 입력](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_2.png){class="glboxshadow"}

    ??? "S/N Code"

        KVM 장치가 검색되지 않거나 같은 LAN에 있지 않은 경우, 일련번호(S/N)를 알고 있다면 이 방법을 사용할 수 있습니다.

        **S/N Code**를 클릭하세요. 팝업 창에서 장치 이름을 지정하고 KVM 장치 밑면 라벨에 인쇄된 일련번호를 입력하세요.

        ![장치 이름과 일련번호 입력](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_sn_code.png){class="glboxshadow"}

    ??? "Dynamic Binding Code"

        동적 코드 연결은 로컬 네트워크에서 진행해야 합니다. 제어 장치와 Comet이 같은 LAN에 연결되어 있는지 확인하세요.

        1. 도메인 이름이나 IP 주소를 사용하여 로컬에서 KVM 콘솔에 로그인하세요. 자세한 내용은 [브라우저를 통한 로컬 액세스 안내](../../faq/local_access_via_browser.md)를 참조하세요.

        2. 오른쪽 상단의 **Cloud Service**로 이동하여 **Bind With Code** 버튼을 클릭하세요.

            ![동적 코드로 연결하는 메뉴](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_1.png){class="glboxshadow"}

        3. 장치 연결에 사용할 8자리 동적 코드가 무작위로 생성됩니다. 코드는 60초 동안 유효합니다. 코드를 클릭하여 복사하세요.

            ![생성된 동적 연결 코드](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_2.png){class="glboxshadow"}

        4. GLKVM 앱으로 돌아가 동적 연결 코드를 입력하고 **Bind**를 클릭하세요.

            ![GLKVM 앱에서 동적 연결 코드 입력](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_dynamic_code.png){class="glboxshadow"}

4. GLKVM 앱을 통해 원격으로 액세스하세요.

    KVM 장치가 계정에 연결되면 앱에서 장치 상태가 **Online**으로 표시됩니다.

    ![온라인 상태인 KVM 장치](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/device_online.png){class="glboxshadow"}

    KVM 장치를 클릭하세요. 새 창이 열리고 장치에 접속하기 시작합니다.

    ![KVM 장치에 접속 중인 GLKVM 앱](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connecting.png){class="glboxshadow"}

    접속이 완료되면 관리자 비밀번호를 입력하여 KVM 장치에 로그인하세요.

    ![GLKVM 앱에서 KVM 관리자 비밀번호 입력](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_login.png){class="glboxshadow"}

    로그인하면 KVM 장치를 통해 제어 대상 장치에 액세스할 수 있습니다.

    ![GLKVM 앱에 표시된 제어 대상 장치 화면](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_access.png){class="glboxshadow"}

### Tailscale {#tailscale}

Comet은 Tailscale과 연동되므로 Tailscale 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet 콘솔에서 **Apps Center** -> **Tailscale**로 이동해 기능을 활성화한 뒤 Comet을 Tailscale 계정에 연결하세요.

제어 장치도 같은 계정에 연결하세요. 그런 다음 제어 장치의 웹 브라우저에 Comet의 **Tailscale 가상 IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고도 Comet에 원격으로 액세스할 수 있습니다.

자세한 내용은 [Tailscale을 통한 원격 액세스 안내](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

### ZeroTier {#zerotier}

Comet은 ZeroTier와 연동되므로 ZeroTier 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet 콘솔에서 **Apps Center** -> **ZeroTier**로 이동해 기능을 활성화하세요.

영문자와 숫자로 이루어진 16자 네트워크 ID를 사용해 Comet과 제어 장치를 같은 ZeroTier 네트워크에 연결하세요. 그런 다음 제어 장치의 웹 브라우저에 Comet의 **ZeroTier IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고도 Comet에 원격으로 액세스할 수 있습니다.

자세한 내용은 [ZeroTier를 통한 원격 액세스 안내](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

### NetBird {#netbird}

Comet은 NetBird와 연동되므로 NetBird 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet 콘솔에서 **Apps Center** -> **NetBird**로 이동해 기능을 활성화한 뒤 Comet을 NetBird 계정에 연결하세요.

제어 장치도 같은 계정에 연결하세요. 그런 다음 제어 장치의 웹 브라우저에 Comet의 **NetBird 가상 IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고도 Comet에 원격으로 액세스할 수 있습니다.

자세한 내용은 [NetBird를 통한 원격 액세스 안내](../../faq/remote_access_via_netbird.md){target="_blank"}를 참조하세요.

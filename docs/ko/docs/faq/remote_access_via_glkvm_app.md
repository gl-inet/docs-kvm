# GLKVM 앱을 통해 원격으로 KVM에 액세스하는 방법 {#how-to-access-kvm-remotely-via-glkvm-app}

시작하기 전에 제어 대상 장치가 GL.iNet KVM에 올바르게 연결되었는지, KVM이 안정적인 네트워크에 연결되었는지 확인하세요.

GLKVM 앱으로 KVM과 제어 대상 장치에 원격으로 액세스하려면 아래 단계를 따르세요.

## 설치 및 로그인 {#install-and-log-in}

1. 제어 장치에 [GLKVM 앱](https://www.gl-inet.com/app-rm/){target="_blank"}을 설치하세요.

2. GLKVM 앱을 열고 GL.iNet 계정으로 로그인하세요.

    ![log in](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_login.jpg){class="glboxshadow"}

    GL.iNet 계정이 없다면 가입 후 로그인하세요.

    ![sign up](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/app_signup.png){class="glboxshadow"}

## KVM 연결 {#bind-your-kvm}

로그인 후 페이지는 다음과 같이 표시됩니다. **Remote Access**를 선택하고 **Add Device**를 클릭하세요.

KVM을 계정에 연결하는 방법에는 자동 검색, S/N 코드, 동적 바인딩 코드의 세 가지가 있습니다.

![add device](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device.png){class="glboxshadow"}

### 자동 검색 {#auto-discover}

이 작업은 로컬 네트워크 내에서 수행되어야 합니다. KVM과 제어 장치가 동일한 LAN에 있는지 확인하세요.

1. **Auto Discover**를 클릭하세요. 사용 가능한 KVM 장치를 자동으로 검색하기 시작합니다.

    ![auto discover 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_1.png){class="glboxshadow"}

2. KVM을 찾아 **Device ID**를 입력하여 계정에 연결하세요.

    ![auto discover 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_auto_2.png){class="glboxshadow"}

### S/N 코드 {#sn-code}

이 방법은 KVM이 검색되지 않거나 동일한 LAN에 없지만 일련 번호(S/N)를 알고 있는 경우에 사용할 수 있습니다.

1. **S/N Code**를 클릭하세요.

2. 팝업 창에서 장치 이름을 지정하고 KVM 장치 하단 라벨에 인쇄된 S/N을 입력하세요.

    ![sn code](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_sn_code.png){class="glboxshadow"}

### 동적 바인딩 코드 {#dynamic-binding-code}

이 기능을 사용하기 전에 KVM 펌웨어를 v1.7로 업그레이드하세요.

이 작업은 로컬 네트워크 내에서 수행되어야 합니다. KVM과 제어 장치가 동일한 LAN에 있는지 확인하세요.

1. 도메인 또는 IP 주소를 사용하여 로컬로 KVM에 로그인하세요. 자세한 내용을 보려면 [여기](../faq/local_access_via_browser.md)를 클릭하세요.

2. 로그인 후 우측 상단의 **Cloud Service**로 이동하여 **Bind With Code**를 클릭하세요.

    ![bind with code 1](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_1.png){class="glboxshadow"}

3. 장치 연결에 사용할 8자리 동적 코드가 무작위로 생성되며, 코드는 60초 동안 유효합니다. 코드를 클릭하여 복사하세요.

    ![bind with code 2](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_2.png){class="glboxshadow"}

4. GLKVM 앱으로 돌아가서 동적 바인딩 코드를 입력하고 **Bind**를 클릭하세요.

    ![dynamic code](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/add_device_dynamic_code.png){class="glboxshadow"}

## 원격 액세스 {#remote-access}

KVM 장치가 계정에 연결되면 앱에 "Online"이 표시됩니다.

![device online](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/device_online.png){class="glboxshadow"}

KVM 장치를 클릭하세요. 새 창이 열리고 연결이 시작됩니다.

![connecting](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connecting.png){class="glboxshadow"}

연결되면 관리자 비밀번호를 입력하여 로그인하세요.

![connected log in](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_login.png){class="glboxshadow"}

이제 KVM 장치에 액세스할 수 있으며 이를 통해 제어 대상 장치에 액세스할 수 있습니다.

![connected access](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_glkvm_app/connected_access.png){class="glboxshadow"}

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

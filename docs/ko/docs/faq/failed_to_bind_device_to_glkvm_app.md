# 장치를 GLKVM 앱에 연결하지 못하면 어떻게 해야 하나요? {#what-should-i-do-if-i-failed-to-bind-device-to-the-glkvm-app}

[GLKVM 앱](https://www.gl-inet.com/app-rm/){target="_blank"}을 사용하면 제어 장치에서 제어 대상 장치에 원격으로 액세스할 수 있습니다. 제어 장치에 앱을 설치하고 GL.iNet KVM 장치를 연결하면 언제 어디서나 제어 대상 장치에 원격으로 액세스할 수 있습니다.

그러나 여러 가지 이유로 장치를 계정에 연결하지 못할 수 있습니다.

해당 해결 방법을 보려면 아래 오류 메시지를 클릭하세요.

??? "Binding failed, unable to obtain basic KVM device information."

    ![binding failed device info error](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/binding_failed_device_info_error.png){class="glboxshadow"}

    1. LED 상태를 확인하세요. LED가 흰색으로 계속 켜져 있고 KVM 장치가 인터넷에 연결되어 있는지 확인하세요.
    2. KVM 장치를 다시 시작하고 2분 동안 기다린 후 다시 연결해 보세요.
    3. S/N 코드로 장치를 추가하는 경우 올바른 S/N을 입력했는지 확인하세요.
    4. **Ping** 명령으로 네트워크를 확인하려면 아래 단계를 따르세요.

        1. 제어 장치를 KVM과 동일한 네트워크에 연결하세요.

        2. 제어 장치에서 브라우저(Chrome 또는 Edge 권장)를 실행하고 주소 표시줄에 `glkvm.local`을 입력하세요. 관리자 암호를 입력하여 로그인하세요.

            ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

        3. 로그인 후 **Toolbox** -> **Terminal**로 이동하여 **Access**를 클릭하여 터미널에 로그인합니다.

            ![access terminal](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/access_terminal.png){class="glboxshadow"}

        4. `google.com`에 핑을 보내 네트워크 상태를 확인합니다.

            ![ping](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/ping_test.png){class="glboxshadow"}

            네트워크가 제대로 작동하면 아래와 같은 결과를 얻을 수 있습니다.

            ![ping](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/ping_success.png){class="glboxshadow"}

            네트워크가 불안정하거나 사용할 수 없는 경우 ISP 또는 라우터 지원팀에 문의하세요.

??? "Device network error, binding failed."

    ![binding failed network error](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/binding_failed_network_error.png){class="glboxshadow"}

    1. LED 상태를 확인하세요. LED가 흰색으로 계속 켜져 있고 KVM 장치가 인터넷에 연결되어 있는지 확인하세요.
    2. KVM 장치를 다시 시작하고 2분 동안 기다린 후 다시 연결해 보세요.
    3. 클라우드 서비스가 활성화되어 있는지 확인하세요.

        이전에 클라우드 서비스를 비활성화한 경우 GLKVM 앱을 통해 장치를 다시 연결할 수 없습니다. 클라우드 서비스를 다시 활성화하려면 도메인 이름이나 IP 주소를 사용하여 KVM에 로컬로 액세스하세요.

    4. **Ping** 명령으로 네트워크를 확인하려면 아래 단계를 따르세요.

        1. 제어 장치를 KVM과 동일한 네트워크에 연결하세요.

        2. 제어 장치에서 브라우저(Chrome 또는 Edge 권장)를 실행하고 주소 표시줄에 `glkvm.local`을 입력하세요. 관리자 암호를 입력하여 로그인하세요.

            ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

        3. 로그인 후 **Toolbox** -> **Terminal**로 이동하여 **Access**를 클릭하여 터미널에 로그인합니다.

            ![access terminal](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/access_terminal.png){class="glboxshadow"}

        4. `google.com`에 핑을 보내 네트워크 상태를 확인합니다.

            ![ping](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/ping_test.png){class="glboxshadow"}

            네트워크가 제대로 작동하면 아래와 같은 결과를 얻을 수 있습니다.

            ![ping](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/ping_success.png){class="glboxshadow"}

            네트워크가 불안정하거나 사용할 수 없는 경우 ISP 또는 라우터 지원팀에 문의하세요.

??? "Binding failed, KVM is already bound by others."

    ![binding failed bound by others](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/binding_failed_bound_by_others.png){class="glboxshadow"}

    이는 KVM 장치가 다른 계정에 연결되어 있음을 의미합니다.

    1. 다른 이메일 주소로 연결했는지 확인하세요. 다른 계정이 있으면 시도해 보세요.

    2. S/N 코드로 장치를 추가하는 경우 올바른 S/N을 입력했는지 확인하세요.

??? "Incorrect Dynamic Binding Code. You have 4 attempts remaining."

    ![incorrect binding code](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/incorrect_binding_code.png){class="glboxshadow"}

    이는 유효하지 않거나 만료된 바인딩 코드를 입력했음을 의미합니다.

    1. KVM 관리 콘솔에 로컬로 로그인하고 오른쪽 상단에 있는 **Cloud Service**로 이동한 후 **Bind with Code**를 클릭하여 동적 바인딩 코드를 받으세요.

    2. GL-RM10 (Comet Pro) 모델의 경우 터치스크린에서도 코드를 얻을 수 있습니다. **Cloud Service** 화면으로 슬라이드하여 **Generate Binding Code**를 클릭하면 터치스크린에 동적 바인딩 코드가 표시됩니다. 바인딩을 완료하려면 GLKVM 앱에 이 바인딩 코드를 입력하세요.

        ![generate binding code](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/binding_code_screen.png){class="glboxshadow"}

    3. 바인딩 코드가 만료되면 **Regenerate**를 클릭하여 새 코드를 받으세요.

??? "Incorrect Device ID. You have 4 attempts remaining."

    ![incorrect device id](https://static.gl-inet.com/docs/kvm/faq/failed_to_bind_device_to_glkvm_app/incorrect_device_id.png){class="glboxshadow"}

    이는 잘못된 장치 ID를 입력했음을 의미합니다.

    1. 하단 라벨에서 올바른 장치 ID를 확인하세요.

    2. 하단 라벨을 확인할 수 없는 경우 로컬 액세스를 통해 장치를 바인딩해 보세요.

        KVM 관리 콘솔에 로컬로 로그인하고 오른쪽 상단에 있는 **Cloud Service**로 이동한 후 **Bind To KVM Cloud**를 클릭하세요. 그런 다음 고유 토큰이 있는 바인딩 페이지로 리디렉션됩니다. 클라우드 계정으로 로그인한 후 기기 정보를 확인하면 바인딩이 완료됩니다.

??? "기타"

    GLKVM 앱이 설치된 제어 장치에 VPN이 활성화되어 있는지 확인하세요.

    AstroWarp, Tailscale 및 ZeroTier를 포함한 모든 VPN 또는 프록시 소프트웨어를 비활성화한 다음 KVM을 GLKVM 앱에 다시 연결해 보세요.

문제가 지속되면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 문의하고 장치 모델, 펌웨어 버전 및 MAC 주소를 알려주십시오.

---

아직도 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

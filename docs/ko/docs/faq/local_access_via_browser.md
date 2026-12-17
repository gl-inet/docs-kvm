# 브라우저를 통해 로컬로 KVM에 액세스하는 방법 {#how-to-access-the-kvm-locally-via-browser}

시작하기 전에 제어 장치와 KVM이 동일한 LAN에 있는지 확인하세요.

웹 브라우저를 통해 KVM에 로컬로 액세스하려면 도메인 이름 또는 IP 주소를 사용할 수 있습니다.

## 도메인을 통한 로컬 액세스 {#local-access-via-domain}

1. 제어 장치에서 브라우저를 여세요. 더 나은 호환성을 위해 Chrome 또는 Edge를 권장합니다.

2. 주소 표시줄에 `glkvm.local`을 입력하세요. GLKVM 로그인 페이지로 이동됩니다. 관리자 비밀번호를 입력하세요.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

    이제 KVM 콘솔에 로컬로 액세스할 수 있으므로 제어 대상 장치에 액세스할 수 있습니다.

    ![local access via domain](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_2.jpg){class="glboxshadow"}

## IP 주소를 통한 로컬 액세스 {#local-access-via-ip-address}

업스트림 네트워크(예: 라우터)에서 KVM의 IP 주소를 찾아 브라우저에 이 IP 주소를 입력합니다. 그런 다음 KVM에 로컬로 액세스할 수 있으므로 제어 대상 장치에 액세스할 수 있습니다.

**GL-AXT1800**(라우터) 및 **GL-RM1 Comet**(KVM)을 예로 들어 보겠습니다. Comet은 이더넷 케이블을 통해 GL-AXT1800 라우터의 LAN 포트에 연결됩니다. 제어 대상 장치가 HDMI 케이블 및 USB 케이블을 통해 Comet에 올바르게 연결되어 있습니다.

KVM 콘솔에 액세스하려면 아래 단계를 따르세요.

1. GL-AXT1800 웹 관리자 패널에 로그인하세요. 이 라우터는 인터넷에 액세스할 수 있도록 설정되어 있어야 합니다.

    ![log in router](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/log_in_router.png){class="glboxshadow"}

2. 라우터의 관리 패널에서 **Client**로 이동하여 클라이언트 목록에서 Comet의 IP 주소를 찾으세요. 아래 그림과 같이 Comet의 IP는 **192.168.8.197**입니다.

    ![find glkvm ip](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/find_glkvm_ip.png){class="glboxshadow"}

3. 브라우저에서 새 탭을 열고 주소 표시줄에 Comet의 IP 주소인 **192.168.8.197**을 입력하세요.

    GLKVM 로그인 페이지로 이동됩니다. 관리자 비밀번호를 입력하세요.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_1.jpg){class="glboxshadow"}

    이제 KVM 콘솔에 로컬로 액세스할 수 있으므로 제어 대상 장치에 액세스할 수 있습니다.

    ![local access via ip](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_ip_2.jpg){class="glboxshadow"}

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

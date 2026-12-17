# 브라우저를 통해 KVM에 액세스할 때 개인 정보 보호 오류 {#privacy-error-when-accessing-kvm-via-browser}

브라우저를 통해 GL.iNet KVM에 액세스할 때 **Your connection isn't private**라는 경고가 나타날 수 있습니다.

![privacy error](https://static.gl-inet.com/docs/kvm/faq/privacy_error_from_your_browser/privacy_error_1.png){class="glboxshadow"}

이 경고는 브라우저가 KVM에서 제공한 SSL/TLS 인증서를 확인할 수 없음을 의미합니다. 예를 들어 인증서는 브라우저에서 신뢰하는 인증 기관에서 발급되지 않았거나 콘솔에 액세스하는 데 사용한 IP 주소 또는 호스트 이름과 일치하지 않을 수 있습니다.

## 이 경고가 표시되는 이유는 무엇입니까? {#why-do-i-get-this-warning}

위의 예에서 **192.168.8.11**은 상위 라우터가 DHCP를 통해 동적으로 할당한 KVM의 로컬 IP 주소입니다.

!!! Note

    GL.iNet KVM이 연결된 라우터의 게이트웨이가 "192.168.x.1"(여기서 x는 사설 네트워크에서 일반적으로 0, 1 또는 8임)인 경우 KVM의 로컬 IP는 "192.168.x.y"여야 합니다(여기서 y는 서브넷의 유효한 호스트 주소입니다).

이 로컬 IP 주소는 공개 웹사이트 대신 GL.iNet KVM 콘솔에 액세스하는 데 사용됩니다.

KVM은 HTTPS 브라우저 액세스를 위해 기본 TLS 인증서를 사용합니다. 브라우저는 공개 웹사이트에서와 마찬가지로 로컬 콘솔에 대한 인증서의 유효성을 검사합니다. 인증서는 신뢰할 수 있고 유효해야 하며 액세스되는 주소와 일치해야 합니다.

브라우저에서 기본 인증서를 신뢰하지 않거나 입력한 로컬 IP 주소 또는 호스트 이름을 포함하지 않는 경우 브라우저에 경고가 표시됩니다. 경고가 KVM에 인증서가 없다는 의미는 아닙니다. HTTPS는 여전히 연결을 암호화할 수 있지만 브라우저는 KVM의 신원을 확인할 수 없습니다.

## 경고를 해결하는 방법은 무엇입니까? {#how-to-resolve-the-warning}

로컬로 액세스할 때는 먼저 해당 주소가 KVM의 주소인지 확인하세요. 그런 다음 **Advanced**와 **Continue to "192.168.8.11"**을 차례로 클릭하세요(정확한 문구는 브라우저에 따라 다릅니다).

![Continue to 192.168.8.11](https://static.gl-inet.com/docs/kvm/faq/privacy_error_from_your_browser/privacy_error_2.jpg){class="glboxshadow"}

그런 다음 GL.iNet KVM 콘솔로 리디렉션됩니다.

![local access to kvm admin](https://static.gl-inet.com/docs/kvm/faq/privacy_error_from_your_browser/local_access.png){class="glboxshadow"}

## 자체 인증서를 사용할 수 있나요? {#can-i-use-my-own-certificate}

예. KVM에 자체 SSL/TLS 인증서를 설치하고 사용할 수 있습니다. 이 기능은 펌웨어 v1.8.0부터 사용할 수 있습니다.

아래 단계를 따르세요.

1. KVM에 액세스하는 데 사용하는 호스트 이름 또는 IP 주소를 포함하는 SSL/TLS 인증서를 준비하세요. 브라우저 경고를 방지하려면 인증서가 유효하고 브라우저에서 신뢰하는 인증 기관에서 발급되어야 합니다. 자체 서명 인증서는 제어 장치에서 해당 인증서를 신뢰하도록 명시적으로 설정하지 않는 한 계속 경고를 발생시킵니다.

2. 그런 다음 KVM 콘솔을 통해 인증서 파일과 개인 키를 업로드하거나 SSH 또는 WinSCP를 통해 교체하세요.

    **방법 1: KVM 콘솔에서 설정**

    KVM 펌웨어 버전에 맞는 단계를 따르세요.

    ??? "펌웨어 v1.10의 경우"

        KVM 콘솔에 로그인하고 톱니바퀴 아이콘을 클릭하여 **Settings** 페이지를 여세요.

        ![1.10 custom cert 1](https://static.gl-inet.com/docs/kvm/faq/privacy_error_from_your_browser/1.10_custom_cert1.png){class="glboxshadow"}

        **Security**를 선택하고 **TLS Certificate** 섹션까지 아래로 스크롤하세요. **Custom**을 클릭한 다음 인증서 파일과 개인 키를 업로드하세요.

        ![1.10custom cert 2](https://static.gl-inet.com/docs/kvm/faq/privacy_error_from_your_browser/1.10_custom_cert2.png){class="glboxshadow"}

    ??? "펌웨어 v1.8~v1.9의 경우"

        KVM 콘솔에 로그인하세요. 오른쪽 상단의 방패 아이콘을 클릭하여 **Security** -> **TLS Certificate**로 이동하세요.

        ![custom cert 1](https://static.gl-inet.com/docs/kvm/faq/privacy_error_from_your_browser/custom_cert1.png){class="glboxshadow"}

        팝업 창에서 **Custom Certificate**를 선택한 후 인증서 파일과 개인 키를 업로드하세요.

        ![custom cert 2](https://static.gl-inet.com/docs/kvm/faq/privacy_error_from_your_browser/custom_cert2.png){class="glboxshadow"}

    **방법 2: SSH 또는 WinSCP 사용**

    SSH 터미널 또는 WinSCP를 통해 KVM의 인증서와 개인 키를 교체할 수 있습니다. 인증서와 키는 다음 디렉터리에 저장됩니다.

    `/etc/kvmd/user/ssl`

    이를 새 SSL 인증서와 개인 키로 교체하세요.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

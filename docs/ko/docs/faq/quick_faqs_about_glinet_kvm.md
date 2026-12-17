# GL.iNet KVM 기본 FAQ {#quick-faqs-about-glinet-kvm}

GL.iNet KVM에 대해 자주 묻는 기본 질문과 답변을 모았습니다.

## 기본 정보 {#basic-information}

**Q1. GL.iNet KVM은 어떤 장치를 제어할 수 있나요?**

A1. GL.iNet KVM은 노트북, 데스크탑, Raspberry Pi, 미니 호스트 등과 같이 HDMI 출력과 USB 입력을 사용하는 모든 장치를 제어할 수 있습니다.

또한 Comet Q (GL-RMQ1)는 비디오 출력을 위해 DisplayPort Alt Mode를 지원하는 USB-C 포트가 있는 모든 장치를 제어할 수 있습니다. HDMI 포트가 필요하지 않습니다. 여기에는 특정 iPhone, iPad, Android 휴대폰, MacBook, Mac mini 및 대부분의 최신 Windows 노트북이 포함되지만 이에 국한되지는 않습니다. 자세한 내용을 보려면 [여기](../user_guide/gl-rmq1/product_overview.md#compatibility)를 클릭하세요.

---

**Q2. GL.iNet KVM을 사용하려면 소프트웨어를 설치해야 하나요?**

A2. 제어 대상 장치에는 Windows, macOS, ChromeOS, Linux 등 운영체제에 관계없이 별도 소프트웨어를 설치할 필요가 없습니다.

제어 장치에 소프트웨어를 설치해야 하는지는 KVM 액세스 방식에 따라 다릅니다.

??? "근거리 제어(Comet 5G에만 해당)"

    **참고**: 이 방법은 Comet 5G (GL-RM10RC)에서만 사용할 수 있습니다.

    Comet 5G는 Wi-Fi Nearby Control 기능을 갖추고 있어 유선 연결 없이도 빠른 로컬 관리가 가능합니다. Comet 5G의 Wi-Fi 네트워크 모드를 AP 모드로 전환하기만 하면 고유한 Wi-Fi SSID가 생성됩니다. Comet 5G 콘솔에 안전하게 액세스하려면 이 SSID에 연결하세요. 자세한 내용을 보려면 [여기](../user_guide/gl-rm10rc/quick_setup_guide.md#nearby-control)를 클릭하세요.

    AP 모드를 활성화하면 Comet 5G의 업스트림 Wi-Fi 연결이 끊어지고 근거리 액세스만 제공됩니다(인터넷 연결 없음).

??? "로컬 제어(Comet X에만 해당)"

    **참고**: 이 방법은 Comet X (GL-RM4PE)에서만 사용할 수 있습니다.

    Comet X는 HDMI OUT 포트와 2개의 추가 USB 포트를 제공하여 로컬 문제 해결, 구성 및 OS 설치에 이상적입니다. 플러그 앤 플레이 로컬 하드웨어 제어를 위해 모니터, 마우스, 키보드를 연결하기만 하면 됩니다. 자세한 내용을 보려면 [여기](../user_guide/gl-rm4pe/quick_setup_guide.md#local-control)를 클릭하세요.

??? "LAN 액세스"

    동일한 LAN(Local Area Network)을 통해 KVM에 액세스하려는 경우 제어 장치에 소프트웨어를 설치할 필요가 없습니다.

    제어 장치에서 브라우저를 열고 주소 표시줄에 KVM의 IP 주소 또는 `glkvm.local`을 입력하면 KVM에 로컬로 액세스할 수 있습니다.

    자세한 내용을 보려면 [여기](local_access_via_browser.md){target="_blank"}를 클릭하세요.

??? "원격 액세스"

    - **GLKVM 앱**

        제어 장치에서 Windows, macOS, Android 또는 iOS를 사용하는 경우 [GLKVM 앱](https://www.gl-inet.com/app-rm/){target="_blank"}을 설치하면 KVM을 통해 제어 대상 장치에 원격으로 액세스할 수 있습니다.

        자세한 내용을 보려면 [여기](remote_access_via_glkvm_app.md){target="_blank"}를 클릭하세요.

    - **클라우드 서비스**

        이 방법은 GLKVM 앱을 설치할 수 없거나 설치를 원하지 않는 사람들에게 이상적입니다.

        KVM을 클라우드 서비스에 연결한 다음 제어 장치의 웹 브라우저에 `glkvm.com`을 입력하여 원격으로 KVM에 액세스할 수 있으므로 GLKVM 앱을 설치하지 않고도 제어 대상 장치에 액세스할 수 있습니다.

        자세한 내용을 보려면 [여기](remote_access_via_cloud.md){target="_blank"}를 클릭하세요.

    - **Tailscale**

        이 방법은 더 많은 단계가 필요하지만 GLKVM 앱이나 클라우드 서비스를 사용할 수 없거나 사용하고 싶지 않은 사람들에게 적합합니다.

        KVM과 제어 장치를 동일한 Tailscale 계정에 연결한 다음 KVM의 Tailscale 가상 IP를 제어 장치의 웹 브라우저에 입력하여 원격으로 KVM에 액세스할 수 있으며, 이로써 제어 대상 장치에 액세스할 수 있습니다.

        자세한 내용을 보려면 [여기](remote_access_via_tailscale.md){target="_blank"}를 클릭하세요.

    - **ZeroTier**

        이 방법은 더 많은 단계가 필요하지만 GLKVM 앱이나 클라우드 서비스를 사용할 수 없거나 사용하고 싶지 않은 사람들에게 적합합니다.

        KVM과 제어 장치를 동일한 ZeroTier 네트워크에 연결한 다음 제어 장치의 웹 브라우저에 KVM의 ZeroTier IP를 입력하여 원격으로 KVM에 액세스할 수 있으며, 이로써 제어 대상 장치에 액세스할 수 있습니다.

        자세한 내용을 보려면 [여기](remote_access_via_zerotier.md){target="_blank"}를 클릭하세요.

    - **NetBird**

        이 방법은 더 많은 단계가 필요하지만 GLKVM 앱이나 클라우드 서비스를 사용할 수 없거나 사용하고 싶지 않은 사람들에게 적합합니다.

        [NetBird](https://netbird.io/){target="_blank"}는 가정 및 기업용 보안 사설 네트워크를 구축할 수 있는 오픈 소스 제로 트러스트 네트워킹 플랫폼입니다. WireGuard® 기반 오버레이 네트워크인 NetBird를 사용하면 언제 어디서나 장치에 안전하게 액세스할 수 있습니다.

        GL.iNet KVM에는 NetBird가 통합되어 있어 원격 액세스를 위해 KVM을 NetBird 가상 네트워크에 연결할 수 있습니다.

        자세한 내용을 보려면 [여기](remote_access_via_netbird.md){target="_blank"}를 클릭하세요.

---

**Q3. GL.iNet KVM에 어떻게 액세스하나요?**

A3. 일반적으로 다음과 같은 다양한 방법을 통해 로컬 또는 원격으로 GL.iNet KVM에 액세스할 수 있습니다.

- [웹 브라우저를 통한 LAN 접속](local_access_via_browser.md){target="_blank"}
- [클라우드 서비스를 통한 원격 접속](remote_access_via_cloud.md){target="_blank"}
- [GLKVM 앱을 통한 원격 액세스](remote_access_via_glkvm_app.md){target="_blank"}
- [Tailscale을 통한 원격 액세스](remote_access_via_tailscale.md){target="_blank"}
- [ZeroTier를 통한 원격 액세스](remote_access_via_zerotier.md){target="_blank"}
- [NetBird를 통한 원격 액세스](remote_access_via_netbird.md){target="_blank"}

또한 일부 GL.iNet KVM 모델은 근거리 제어 또는 로컬 제어를 지원하므로 다른 라우터에 연결하지 않고도 현장에서 액세스할 수 있습니다.

- [근거리 제어(Comet 5G 전용)](../user_guide/gl-rm10rc/quick_setup_guide.md#nearby-control){target="_blank"}
- [로컬 제어(Comet X에만 해당)](../user_guide/gl-rm4pe/quick_setup_guide.md#local-control){target="_blank"}

---

**Q4. GL.iNet KVM에 원격으로 액세스하려면 WAN에 포트를 열어야 하나요?**

A4. 아니요. 포트를 열거나 공인 IP 주소를 사용할 필요가 없습니다.

---

**Q5. GLKVM 앱은 ChromeOS와 Linux를 지원하나요?**

A5. 아니요. 현재 ChromeOS 또는 Linux에는 GLKVM 앱을 설치할 수 없습니다.

따라서 제어 장치에서 ChromeOS 또는 Linux를 사용하는 경우 GLKVM 앱으로 제어 대상 장치에 원격 액세스할 수 없습니다.

그러나 <u> 클라우드 서비스</u>, <u>Tailscale</u>, <u>ZeroTier</u> 또는 <u>NetBird</u>를 사용하여 원격 액세스를 달성할 수 있습니다. 자세한 내용은 위의 Q3을 참조하세요.

또는 웹 브라우저를 통해 로컬로 KVM에 액세스할 수 있습니다. 자세한 내용은 위의 Q3을 참조하세요.

---

**Q6. Comet (GL-RM1)은 무선 네트워크에 연결할 수 있나요?**

A6. 아니요. Comet (GL-RM1)은 무선 네트워크 연결을 지원하지 않습니다.

인터넷에 접속하려면 이더넷 케이블을 통해 네트워크 장치(예: 라우터)에 연결해야 합니다.

Wi-Fi를 지원하는 KVM을 선호하는 경우 다음 모델을 고려할 수 있습니다.

* [Comet Pro (GL-RM10)](https://www.gl-inet.com/products/gl-rm10/){target="_blank"}
* [Comet 5G (GL-RM10RC)](https://www.gl-inet.com/products/gl-rm10rc/){target="_blank"}
* [Comet Q (GL-RMQ1)](https://www.gl-inet.com/products/gl-rmq1/){target="_blank"}

---

## 전원 제어 {#power-control}

**Q1. GL.iNet KVM으로 대상 장치의 전원을 원격으로 켜고 끌 수 있나요?**

A1. GL.iNet KVM을 사용하면 아래 방법을 통해 대상 장치의 전원을 원격으로 켜고 끌 수 있습니다.

- Wake-on-LAN(내장 소프트웨어 서비스)

- [ATX Board](../user_guide/gl-atx-board/index.md){target="_blank"} (별도 판매, Comet Q에서는 작동하지 않습니다.)

- [FingerBot](../user_guide/gl-fgb-01/index.md){target="_blank"} (별도 판매, Comet Q에서는 작동하지 않음)

---

**Q2. ATX Board를 원격 전원 제어에 어떻게 사용하나요?**

A2. [ATX Board 사용 설명서](../user_guide/gl-atx-board/index.md){target="_blank"}를 참조하세요.

---

## 기능 {#features}

!!! Tip

    다음은 몇 가지 일반적인 기능에 대한 FAQ입니다. 전체 기능에 대한 자세한 내용은 해당 [사용자 가이드](../user_guide/index.md)를 참조하세요.

**Q1. KVM 클라우드 서비스를 반드시 사용해야 하나요?**

A1. 아니요. 클라우드 서비스는 선택 사항입니다.

원격 액세스를 위해 클라우드에 의존하지 않는 경우 Tailscale, ZeroTier 및 NetBird와 같은 타사 오버레이 네트워킹 도구를 사용할 수 있습니다.

---

**Q2. GL.iNet KVM 한 대로 여러 장치를 제어할 수 있나요?**

A2. 다음 GL.iNet KVM은 하나의 대상 장치만 제어할 수 있습니다.

* Comet (GL-RM1)
* Comet PoE (GL-RM1PE)
* Comet Pro (GL-RM10)
* Comet 5G (GL-RM10RC)
* Comet Q (GL-RMQ1)

그러나 Comet X (GL-RM4PE)는 최대 4개의 대상 장치에 동시에 연결할 수 있지만 한 번에 하나의 장치만 제어할 수 있습니다. 현장에 있을 때는 전면 패널의 물리적 버튼을 사용하고, 자리를 비울 때는 원격 콘솔을 통해 연결된 4개의 장치 사이를 빠르게 전환할 수 있습니다.

Comet X (GL-RM4PE)는 후면 패널에 4개의 독립 채널을 갖추고 있습니다. 각 채널에는 비디오 신호 전송을 위한 HDMI 포트, 키보드 및 마우스 신호 전송을 위한 Type-C 포트, USB 주변 장치(예: Fingerbot 또는 ATX Board)용 USB 2.0 포트가 함께 제공됩니다.

---

**Q3. Wake-on-LAN이란 무엇인가요?**

A3. WOL(Wake-on-LAN)은 컴퓨터나 장치의 전원을 원격으로 켜거나 네트워크를 통해 저전력 상태에서 깨어날 수 있는 기술입니다. 대상 장치의 MAC 주소가 포함된 "마법 패킷"을 전송하여 장치가 시작되도록 하는 방식으로 작동합니다. 일반적인 용도로는 원격 관리, 에너지 절약 대기 구성, 중앙 집중식 시스템 관리 등이 있습니다.

---

**Q4. GL.iNet KVM은 Mouse Jiggle을 지원하나요?**

A4. 예. KVM 콘솔에서 Mouse Jiggle을 활성화할 수 있습니다.

Mouse Jiggler 기능은 미세한 마우스 움직임을 주기적으로 시뮬레이션하여 원격 회의나 서버 관리 중 장시간 입력이 없어 컴퓨터(즉, 제어 대상 장치)가 절전 모드로 전환되는 것을 방지합니다.

---

**Q5. GL.iNet KVM은 양방향 오디오를 지원하나요?**

A5. 예. KVM 콘솔에서 Speaker와 Microphone을 활성화하면 오디오를 양방향으로 전송할 수 있습니다.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

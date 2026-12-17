# KVM의 고정 IP를 설정하는 방법 {#how-to-set-a-static-ip-for-kvm}

이 튜토리얼에서는 상위 라우터가 고정 IP를 할당할 수 없을 때 GL.iNet KVM 콘솔에서 직접 고정 IP를 설정하는 방법을 설명합니다.

펌웨어 버전에 맞는 단계를 따르세요.

## 펌웨어 v1.9 이하 {#firmware-v19-and-earlier}

다음 단계에서는 Comet (GL-RM1)을 예로 사용합니다.

1. Comet 콘솔에 로그인하고 **Settings** -> **Network**로 이동하세요. IP 주소 또는 오른쪽 화살표 아이콘을 클릭하세요.

    ![settings-network](https://static.gl-inet.com/docs/kvm/tutorials/set_static_ip/settings-network.png){class="glboxshadow"}

2. **Static**으로 전환하세요. Comet에 사용할 서브넷 범위 내의 IP 주소와 넷마스크, 게이트웨이, DNS 서버를 입력한 다음 **Confirm**을 클릭하세요.

    ![ethernet-settings-static](https://static.gl-inet.com/docs/kvm/tutorials/set_static_ip/ethernet-settings-static.png){class="glboxshadow"}

## 펌웨어 v1.10 이상 {#firmware-v110-and-above}

다음 단계에서는 Comet Pro(GL-RM10)를 예로 사용합니다.

1. Comet Pro 콘솔에 로그인하고 탐색 모음의 Settings 아이콘을 클릭하여 설정 페이지를 여세요.

    ![setting network](https://static.gl-inet.com/docs/kvm/tutorials/set_static_ip/setting_network.png){class="glboxshadow"}

2. **Network**로 이동하여 Ethernet Settings의 **Static** 버튼을 클릭하세요. Comet Pro에 사용할 서브넷 범위 내의 IP 주소와 넷마스크, 게이트웨이, DNS 서버를 입력한 다음 **Confirm**을 클릭하세요.

    ![ethernet settings static](https://static.gl-inet.com/docs/kvm/tutorials/set_static_ip/ethernet_settings_static.png){class="glboxshadow"}

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

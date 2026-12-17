# U-Boot를 통한 KVM 작동 불능 상태 복구 방법 {#how-to-unbrick-kvm-via-u-boot}

DIY 프로젝트를 진행하거나 잘못된 펌웨어를 설치하여 KVM이 작동 불능 상태가 되면 전원이 정상적으로 켜지지 않을 수 있습니다. 이 경우 U-Boot 복구 기능을 사용하여 펌웨어를 다시 설치할 수 있습니다.

**참고:** GL-RMQ1 (Comet Q)은 U-Boot를 통한 펌웨어 설치를 지원하지 않습니다. USB OTG를 통해 복구하세요. [USB OTG를 통한 KVM 작동 불능 상태 복구 방법](../tutorials/how_to_unbrick_kvm_via_usb_otg.md)을 참조하세요.

## 지원되는 모델 {#supported-models}

!!! note "지원되는 모델"
    - GL-RM1 (Comet)
    - GL-RM1PE (Comet PoE)
    - GL-RM10 (Comet Pro)
    - GL-RM10RC (Comet 5G)
    - GL-RM4PE (Comet X)

!!! note "지원되지 않는 모델"
    - GL-RMQ1 (Comet Q)

## 준비 {#preparation}

복구에 필요한 다음 도구를 준비하세요.

- 이더넷 포트가 있는 컴퓨터 또는 노트북. 컴퓨터에 이더넷 포트가 없으면 추가 USB-이더넷 어댑터가 필요합니다.
- 전원 어댑터(KVM용)
- 핀(리셋 핀홀에 삽입하기 위한 것)

## 작동 불능 상태 복구 단계 {#unbrick-steps}

복구가 실패하지 않도록 다음 단계를 순서대로 진행하세요.

1. [KVM 펌웨어 다운로드 센터](https://dl.gl-inet.com/kvm){target="_blank"}에서 컴퓨터로 펌웨어를 다운로드하세요.

2. KVM의 전원 연결을 분리하세요. 컴퓨터를 KVM의 이더넷 포트에 연결하세요.

3. 재설정 버튼을 누른 상태에서 **KVM의 전원을 켜세요**. **아래에서 해당 모델의 안내에 따라 재설정 버튼을 놓으세요.** 터치스크린이 있는 모델은 화면에 버튼을 놓으라는 메시지가 나타날 때만 버튼을 놓으세요.

    !!! note "장치 모델별 LED 깜박임 패턴"

        - **Comet (GL-RM1)**: 재설정 버튼을 누르고 있으면 파란색 LED가 5번 깜박입니다. 5번 깜박인 후 재설정 버튼을 놓으면 파란색 LED가 계속 켜져 있습니다.

        - **Comet PoE (GL-RM1PE)**: 재설정 버튼을 누르고 있으면 파란색 LED가 5번 깜박입니다. 5번 깜박인 후 재설정 버튼을 놓으면 파란색 LED가 계속 켜져 있습니다.

        - **Comet Pro (GL-RM10)**: 재설정 버튼을 누른 상태에서 KVM의 전원을 켜고 약 5초 동안 버튼을 계속 누르세요. 화면의 메시지를 확인하고 버튼을 놓으라는 메시지가 표시될 때만 놓으세요. 그러면 U-Boot 모드로 진입합니다.

        - **Comet 5G (GL-RM10RC)**: 재설정 버튼을 누른 상태에서 KVM의 전원을 켜고 약 5초 동안 버튼을 계속 누르세요. 화면의 메시지를 확인하고 버튼을 놓으라는 메시지가 표시될 때만 놓으세요. 그러면 U-Boot 모드로 진입합니다.

        - **Comet X (GL-RM4PE)**: 재설정 버튼을 누른 상태에서 KVM의 전원을 켜고 약 5초 동안 버튼을 계속 누르세요. 화면의 메시지를 확인하고 버튼을 놓으라는 메시지가 표시될 때만 놓으세요. 그러면 U-Boot 모드로 진입합니다.

4. 컴퓨터의 IP 주소를 **192.168.1.2**로 수동으로 설정합니다. 아래의 다양한 운영 체제에 대한 단계별 가이드를 확인하세요.

    ??? "Windows 7 / Windows 10"

        1. **Control Panel** -> **Network and Internet** -> **Network and Sharing Center** -> **Change adapter settings**로 이동합니다.

        2. **Local Area Connection** -> **Properties**를 마우스 오른쪽 버튼으로 클릭하세요.

        3. **Internet Protocol Version 4 (TCP/IPv4)** -> **Properties**를 클릭하세요.

        4. **IP address**를 `192.168.1.2`로 수동으로 설정하십시오.

            ![ipv4 properties](https://static.gl-inet.com/docs/kvm/faq/debrick/win7_set_ip.jpg){class="glboxshadow"}

        5. **Subnet mask**를 `255.255.255.0`로 설정하고 **Default gateway**를 `192.168.1.1`로 설정합니다.

        6. **Preferred DNS server**는 비워둘 수 있습니다. 필요한 경우 `192.168.1.1` 또는 `8.8.8.8`로 설정합니다.

        7. **OK** 버튼을 클릭하세요.

    ??? "Windows 11"

        1. 설정을 엽니다.

        2. **Network & Internet**을 클릭하세요.

        3. **Ethernet** 탭을 클릭합니다.

            ![windows 11 ethernet](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet.png){class="glboxshadow"}

        4. "IP assignment" 섹션에서 **Edit** 버튼을 클릭합니다.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit1.png){class="glboxshadow"}

        5. **Manual** 옵션을 선택합니다.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit2.png){class="glboxshadow"}

        6. **IPv4 toggle** 스위치를 켜십시오.

        7. 정적 **IP address**를 **192.168.1.2**로 설정합니다.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/kvm/faq/debrick/win11_ethernet_ip_edit3.png){class="glboxshadow"}

        8. **Subnet mask**를 **255.255.255.0**로 설정하고 **Gateway**를 `192.168.1.1`로 설정합니다.

        9. **Preferred DNS**는 비워둘 수 있습니다. 필요한 경우 `192.168.1.1` 또는 `8.8.8.8`로 설정합니다.

        10. **Save** 버튼을 클릭하세요.

    ??? "macOS"

        **참고**: 다음 단계에서는 macOS Big Sur 11 인터페이스를 예로 사용합니다. 다른 macOS 버전의 경우 [Apple 지원](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"}을 참조하고 macOS 버전을 선택하여 지침을 확인하세요.

        1. 화면 왼쪽 상단에 있는 **Apple** 아이콘을 클릭하고 **System Preferences**를 선택하세요.

            ![macos system preferences](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences.png){class="glboxshadow"}

        2. **Network**를 클릭하세요.

            ![macos system preferences network](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_system_preferences_network.png){class="glboxshadow"}

        3. 왼쪽에서 **Ethernet**을 클릭한 다음 **Configure IPv4** 옆에 있는 드롭다운 상자를 클릭하고 **Manually**를 선택합니다. USB 이더넷 어댑터를 사용하는 경우 이더넷이 검색되지 않고 USB 이더넷 어댑터 이름으로 표시될 수 있습니다.

            ![macos ip manually](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_1.png){class="glboxshadow"}

        4. **IPv4 Address**를 `192.168.1.2`로, **Subnet Mask**를 `255.255.255.0`로, **Router**를 `192.168.1.1`로 설정한 후 오른쪽 하단에 있는 **Apply** 버튼을 클릭하세요.

            ![macos ip manually](https://static.gl-inet.com/docs/kvm/faq/debrick/mac_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        다음 단계에서는 Ubuntu 24.04 LTS Desktop을 예로 사용합니다.

        1. **Settings** -> **Network**를 연 다음 **Wired** 연결 옆에 있는 기어 아이콘을 클릭합니다.

            ![linux ip manually 1](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_1.png){class="glboxshadow"}

        2. **IPv4** 탭을 선택하고 **IPv4 Method**를 **Manual**로 설정합니다. **Addresses**에서 **Address**를 `192.168.1.2`로 설정하고 **Netmask**를 `255.255.255.0`로 설정합니다.

            ![linux ip manually 2](https://static.gl-inet.com/docs/kvm/faq/debrick/linux_ip_manually_2.png){class="glboxshadow"}

        3. **Apply**를 클릭한 다음 유선 연결을 껐다가 다시 켜면 변경 사항이 적용됩니다.

5. 브라우저에서 **http://192.168.1.1**에 접속하세요. U-Boot 웹 UI입니다.

    ![Uboot web ui](https://static.gl-inet.com/docs/kvm/faq/debrick/uboot_ui.png){class="glboxshadow" width="700"}

    !!! Note

        - U-Boot 웹 UI에 액세스하지 못한 경우 컴퓨터에서 실행 중인 VPN 또는 프록시 소프트웨어가 있는지 확인하세요. VPN 또는 프록시 소프트웨어가 있는 경우 비활성화합니다.

        - 위의 U-Boot 웹 UI는 생산 날짜에 따라 U-Boot 버전이 다르기 때문에 보시는 것과 완전히 동일하지 않을 수 있습니다. 보안상의 이유로 현재 별도의 U-Boot 업그레이드를 제공하지 않습니다.

6. **Choose file**을 클릭하고 펌웨어 파일을 선택합니다. 그런 다음 **Update firmware** 버튼을 클릭하세요.

7. 약 3분 동안 기다리세요. **업데이트하는 동안 KVM 전원을 끄지 마세요.** 펌웨어 쓰기가 완료되면 KVM이 자동으로 다시 시작됩니다.

8. 4단계에서 수행한 컴퓨터 IP 설정을 되돌립니다.

9. 컴퓨터와 KVM 사이의 이더넷 케이블을 뽑은 다음, 이 이더넷 케이블이나 Wi-Fi를 통해 KVM을 네트워크 소스(예: 라우터 또는 네트워크 스위치)에 연결하십시오.

    KVM이 인터넷에 액세스할 수 있도록 약 1분 정도 기다립니다. 그러면 KVM에 다시 액세스할 수 있습니다.

    **참고:** 설정은 일반적으로 유지됩니다. 그러나 구성 오류로 인해 복구가 필요한 시스템 오류가 발생한 경우 기본값으로 되돌아갑니다.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

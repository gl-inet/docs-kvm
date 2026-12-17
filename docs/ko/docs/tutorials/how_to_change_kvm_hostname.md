# KVM 호스트 이름을 변경하는 방법 {#how-to-change-kvm-hostname}

GL.iNet KVM의 기본 호스트 이름은 **glkvm**입니다. 따라서 같은 네트워크에 연결되어 있으면 `glkvm.local` 도메인을 통해 로컬로 액세스할 수 있습니다.

이 튜토리얼에서는 KVM 콘솔과 터미널 명령을 사용하여 호스트 이름을 변경하는 두 가지 방법을 설명합니다.

## 방법 1. KVM 콘솔 {#method-1-kvm-console}

> **참고**: 이 기능은 펌웨어 버전 1.7.0 이상에서 사용할 수 있습니다.

### 펌웨어 v1.10 이상 {#firmware-v110-and-above}

1.  KVM에 로그인하고 탐색 모음의 Settings 아이콘을 클릭하여 설정 페이지를 여세요.

    ![settings network](https://static.gl-inet.com/docs/kvm/tutorials/change_hostname/settings-network.png){class="glboxshadow"}

2. **Network**로 이동하여 원하는 호스트 이름을 입력하면 변경 사항이 적용됩니다.

    ![modify hostname](https://static.gl-inet.com/docs/kvm/tutorials/change_hostname/modify-hostname.png){class="glboxshadow"}

### 펌웨어 v1.9 이하 {#firmware-v19-and-earlier}

1. KVM에 로그인하고 **Settings** -> **Network**로 이동하세요. 호스트 이름이나 오른쪽 화살표 아이콘을 클릭하세요.

    ![settings network](https://static.gl-inet.com/docs/kvm/tutorials/change_hostname/settings_network.png){class="glboxshadow"}

2. 원하는 호스트 이름을 입력하고 **Apply**를 클릭하세요.

    ![modify hostname](https://static.gl-inet.com/docs/kvm/tutorials/change_hostname/modify_hostname.png){class="glboxshadow"}

## 방법 2. 터미널 명령 {#method-2-terminal-commands}

1. KVM에 로그인하고 **Toolbox** -> **Terminal**로 이동하세요. **Access**를 클릭하세요.

    ![access terminal](https://static.gl-inet.com/docs/kvm/tutorials/change_hostname/access_terminal.png){class="glboxshadow"}

2. 터미널에 다음 명령을 입력하고 Enter를 누르세요("example"을 원하는 호스트 이름으로 바꾸세요). 그러면 KVM이 다시 시작됩니다.

    `echo example > /etc/hostname && reboot`

    ![input command](https://static.gl-inet.com/docs/kvm/tutorials/change_hostname/input_command.png){class="glboxshadow"}

3. 다시 시작될 때까지 기다리세요. 이후 새 호스트 이름으로 KVM에 액세스할 수 있습니다.

    ![access new hostname](https://static.gl-inet.com/docs/kvm/tutorials/change_hostname/access_new_hostname.png){class="glboxshadow"}

    호스트 이름을 잊었거나 변경 사항이 적용되었는지 확인하려면 터미널에 다음 명령을 입력하여 현재 호스트 이름을 확인하세요.

    `cat /etc/hostname`

    ![verify hostname](https://static.gl-inet.com/docs/kvm/tutorials/change_hostname/verify_hostname.png){class="glboxshadow"}

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

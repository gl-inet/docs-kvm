# 가상 미디어를 사용해 제어 대상 컴퓨터에 원격으로 OS를 설치하는 방법 {#how-to-install-an-os-on-the-controlled-computer-remotely-using-virtual-media}

이 튜토리얼에서는 GL.iNet KVM의 가상 미디어 기능을 사용하여 제어 대상 컴퓨터에 운영 체제를 원격으로 설치하는 방법을 설명합니다.

1. GL.iNet KVM에 로그인하고 **Virtual Media**로 이동하세요.

2. 운영 체제의 ISO 파일을 가상 미디어에 업로드하세요.

    ![upload file](https://static.gl-inet.com/docs/kvm/tutorials/install_os_remotely/upload_file.png){class="glboxshadow"}

3. 업로드가 완료되면 **Mount To Remote**를 클릭하고 **Image mounting**을 선택하여 ISO 이미지를 마운트하세요.

    ![image mounting](https://static.gl-inet.com/docs/kvm/tutorials/install_os_remotely/image-mounting-1.png){class="glboxshadow"}

    이미지 파일을 선택하고 **Mount Image**를 클릭하세요.

    ![image mounting](https://static.gl-inet.com/docs/kvm/tutorials/install_os_remotely/image-mounting-2.png){class="glboxshadow"}

4. 원격 제어 대상 컴퓨터를 재부팅하고 부팅 중에 **해당 키를 즉시 누르세요**(이 예에서는 DEL). BIOS/UEFI로 진입합니다.

    ![enter bios](https://static.gl-inet.com/docs/kvm/tutorials/install_os_remotely/enter_bios.png){class="glboxshadow"}

5. 부팅 메뉴에서 **"Glinet Flash Drive 1.00"**을 Boot Option #1로 설정하세요.

    ![set boot option priority](https://static.gl-inet.com/docs/kvm/tutorials/install_os_remotely/set_boot_option_priority.png){class="glboxshadow"}

6. 설정을 저장하고 BIOS를 종료하세요. 그러면 시스템이 마운트된 ISO로 부팅하여 운영 체제 설치를 시작합니다.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

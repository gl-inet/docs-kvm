# 클라우드를 통해 원격으로 KVM에 액세스하는 방법 {#how-to-access-kvm-remotely-via-cloud}

시작하기 전에 다음 사항을 확인하세요.

- 제어 대상 장치가 KVM에 올바르게 연결되어 있습니다.

- KVM이 안정적인 네트워크에 연결되어 있습니다.

- 클라우드 계정에 장치를 연결하는 작업은 로컬 네트워크에서 해야 하므로 KVM에 로컬로 액세스할 수 있어야 합니다.

클라우드 서비스로 KVM과 제어 대상 장치에 원격으로 액세스하려면 아래 단계를 따르세요.

## KVM을 클라우드에 연결 {#bind-your-kvm-to-the-cloud}

KVM을 클라우드에 연결하는 방법에는 일반 연결과 동적 코드로 연결하는 두 가지가 있습니다.

- **일반 연결**: KVM 콘솔에서 "Bind To KVMCloud"를 클릭하면 토큰이 포함된 장치 연결 페이지가 열립니다. 클라우드 계정에 로그인한 후 장치 정보를 확인하면 연결이 완료됩니다.

- **동적 코드로 연결**: KVM 콘솔에서 "Bind With Code"를 클릭하면 장치 연결에 사용할 8자리 동적 코드가 무작위로 생성됩니다. 클라우드 계정에 로그인한 후 코드를 입력하면 연결이 완료됩니다.

### 일반 연결 {#regular-binding}

IP 주소 또는 도메인을 통해 로컬로 KVM에 로그인하고 오른쪽 상단에 있는 **Cloud Service**로 이동하세요. **Bind To Cloud**를 클릭하세요.

![bind to cloud](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_to_cloud.png){class="glboxshadow"}

로그인 페이지로 리디렉션됩니다. GL.iNet 계정 정보를 입력하고 **Log In**을 클릭하세요.

![bind device login](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_1.png){class="glboxshadow"}

장치 정보를 확인하고 **Bind**를 클릭하세요.

![bind device confirm](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_2.png){class="glboxshadow"}

잠시 기다리면 장치가 계정에 성공적으로 연결됩니다. **Done**을 클릭하세요.

![bind device success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/bind_device_3.png){class="glboxshadow"}

### 동적 코드로 연결 {#dynamic-code-binding}

참고: 이 기능을 사용하기 전에 KVM 펌웨어를 버전 1.7로 업그레이드하세요.

1. 도메인이나 IP 주소를 사용하여 로컬로 GL.iNet KVM에 로그인하세요. 자세한 내용을 보려면 [여기](../faq/local_access_via_browser.md)를 클릭하세요.

2. 로그인 후, 우측 상단의 **Cloud Service**로 이동하여 **Bind With Code**를 클릭하세요.

    ![bind with code 1](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_1.png){class="glboxshadow"}

3. 장치 연결에 사용할 8자리 동적 코드가 무작위로 생성되며, 코드는 60초 동안 유효합니다. 코드를 클릭하여 복사하세요.

    ![bind with code 2](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_2.png){class="glboxshadow"}

4. [https://glkvm.com/](https://glkvm.com/){target="_blank"}를 방문하여 GL.iNet 클라우드 계정으로 로그인하세요.

    ![bind with code 3](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_3.png){class="glboxshadow"}

5. 로그인 후 페이지는 다음과 같이 표시됩니다.

    ![bind with code 4](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_4.png){class="glboxshadow"}

    **Add Device**를 클릭하고 **Bind with Code**를 선택하세요.

    ![bind with code 5](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_5.png){class="glboxshadow"}

6. 팝업 창에 8자리 동적 코드를 입력한 후 **Bind**를 클릭하세요.

    ![bind with code 6](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_6.png){class="glboxshadow"}

    **참고**: 동적 코드는 60초 동안 유효합니다. 동적 코드가 만료되면 KVM 콘솔로 돌아가서 **Regenerate Code**를 클릭하여 새 코드를 받으세요.

    ![regenerate code](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/regenerate_code.png){class="glboxshadow"}

    그러면 장치가 클라우드 계정에 성공적으로 연결됩니다.

## 클라우드를 통한 원격 액세스 {#remote-access-via-cloud}

브라우저를 열고(예: Google Chrome 사용) 주소 표시줄에 `glkvm.com`을 입력하세요. 로그인 페이지가 나타납니다. GL.iNet 계정으로 로그인하세요.

![remote access login](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_1.png){class="glboxshadow"}

로그인하면 계정에 연결된 장치가 표시됩니다. 원격으로 접속하려는 장치를 클릭하세요.

![remote access select device](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_2.jpg){class="glboxshadow"}

새로 열린 웹페이지에서 관리자 비밀번호를 입력하여 로그인하세요.

![remote access admin](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_3.png){class="glboxshadow"}

이제 클라우드를 통해 KVM과 제어 대상 장치에 원격으로 액세스할 수 있습니다.

![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_4.png){class="glboxshadow"}

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

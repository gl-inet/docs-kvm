# 동적 코드를 통해 KVM을 클라우드 서비스에 연결하는 방법 {#how-to-bind-kvm-to-the-cloud-via-dynamic-code}

> 참고: 이 기능을 사용하기 전에 KVM 펌웨어를 버전 1.7로 업그레이드하세요.

이 튜토리얼에서는 동적 코드를 통해 GL.iNet KVM을 클라우드 서비스에 간편하게 연결하는 방법을 설명합니다.

## 장치 연결 단계 {#binding-steps}

1. 도메인이나 IP 주소를 사용하여 로컬에서 GL.iNet KVM에 로그인하세요. 자세한 내용은 [여기](../faq/local_access_via_browser.md)를 참고하세요.

2. 로그인한 후 오른쪽 상단의 **Cloud Service**로 이동하여 **Bind With Code**를 클릭하세요.

    ![bind with code 1](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_1.png){class="glboxshadow"}

3. 장치 연결을 위한 8자리 동적 코드가 무작위로 생성됩니다. 코드는 60초 동안 유효합니다. 코드를 클릭하여 복사하세요.

    ![bind with code 2](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_2.png){class="glboxshadow"}

4. [https://glkvm.com/](https://glkvm.com/){target="_blank"}에 접속하여 GL.iNet 클라우드 계정으로 로그인하세요.

    ![bind with code 3](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_3.png){class="glboxshadow"}

5. 로그인하면 다음과 같은 페이지가 표시됩니다.

    ![bind with code 4](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_4.png){class="glboxshadow"}

    **Add Device**를 클릭하고 **Bind with Code**를 선택하세요.

    ![bind with code 5](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_5.png){class="glboxshadow"}

6. 팝업 창에 8자리 동적 코드를 입력하고 **Bind**를 클릭하세요.

    ![bind with code 6](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_6.png){class="glboxshadow"}

    **참고**: 동적 코드는 60초 동안 유효합니다. 코드가 만료되면 KVM 콘솔로 돌아가 **Regenerate Code**를 클릭하여 새 코드를 생성하세요.

    ![regenerate code](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/regenerate_code.png){class="glboxshadow"}

7. 장치가 클라우드 계정에 연결됩니다. **Done**을 클릭하세요.

    ![bind with code 7](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_7.png){class="glboxshadow"}

    장치 목록에 KVM이 표시됩니다. 이제 클라우드 서비스를 통해 원격으로 액세스할 수 있습니다.

    ![bind with code 8](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/bind_with_code_8.png){class="glboxshadow"}

8. 원격으로 액세스하려는 장치를 클릭하세요. 새로 열린 웹 페이지에 관리자 비밀번호를 입력하여 로그인하세요.

    ![remote access admin](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_3.png){class="glboxshadow"}

    이제 클라우드 서비스를 통해 KVM과 제어 대상 장치에 원격으로 액세스할 수 있습니다.

    ![remote access success](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_cloud/remote_access_4.png){class="glboxshadow"}

## 자주 묻는 질문 {#faq}

1. **질문: 동적 코드의 유효 시간은 얼마인가요? 만료되면 어떻게 해야 하나요?**

    답변: 동적 코드는 60초 동안 유효합니다. 코드가 만료되면 KVM 콘솔로 돌아가 **Regenerate Code**를 클릭하여 새 코드를 생성하세요.

    ![regenerate code](https://static.gl-inet.com/docs/kvm/tutorials/bind_to_cloud_via_code/regenerate_code.png){class="glboxshadow"}

2. **질문: 동적 코드가 생성되지 않으면 어떻게 해야 하나요?**

    답변: 네트워크가 불안정하거나 상위 DNS 설정에 문제가 있으면 동적 코드가 생성되지 않을 수 있습니다.

    - 네트워크가 안정적인지 확인하거나 다른 네트워크로 전환한 후 다시 시도하세요.

    - 상위 DNS 설정을 변경하고 코드를 다시 생성하세요.

    문제가 지속되면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 지원팀에 문의하세요.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

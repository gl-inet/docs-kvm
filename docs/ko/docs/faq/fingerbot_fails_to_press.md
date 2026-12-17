# Fingerbot 사용 시 "Press Failed" 메시지가 표시되면 어떻게 해야 하나요? {#what-should-i-do-if-i-see-press-failed-when-using-fingerbot}

Fingerbot을 사용할 때 KVM 콘솔에 "Press Failed"가 표시되면 Fingerbot과 KVM 장치 사이에 페어링 문제가 있을 수 있습니다.

아래 단계에 따라 기존 페어링을 제거하고 Fingerbot을 다시 페어링하세요.

1. KVM에 로그인하고 **Toolbox** -> **Terminal** -> **Access Terminal**로 이동하여 터미널을 엽니다.

2. 다음 명령을 순서대로 실행합니다.

    ```
    bluetoothctl
    ```
    ```
    scan on
    ```

    ![open bluetoothctl](https://static.gl-inet.com/docs/kvm/faq/fingerbot_fails_to_press/bluetoothctl.png){class="glboxshadow"}

    잠시 기다린 후 `scan off`를 실행하여 스캔을 중지합니다.

3. 감지된 모든 Bluetooth 장치를 보려면 `devices`를 실행하십시오. Fingerbot(FGB로 표시됨)을 찾아 해당 MAC 주소를 기록해 두십시오.

    ![devices](https://static.gl-inet.com/docs/kvm/faq/fingerbot_fails_to_press/devices.png){class="glboxshadow"}

4. bluetoothctl 세션을 종료하려면 `exit`를 입력하세요. 그런 다음 아래 명령을 실행하여 이전 페어링 기록을 제거하세요. 이 MAC 주소를 Fingerbot의 실제 MAC 주소로 바꾸세요.

    ```
    bluetoothctl remove E1:2D:B2:75:D5:BC
    ```

5. 다음 명령을 사용하여 Fingerbot을 다시 페어링하세요. 이 MAC 주소를 Fingerbot의 실제 MAC 주소로 바꾸세요.

    ```
    fingerbot pair E1:2D:B2:75:D5:BC
    ```

    ![repair fingerbot](https://static.gl-inet.com/docs/kvm/faq/fingerbot_fails_to_press/repair.png){class="glboxshadow"}

    작업이 성공하면 터미널에 **Done**이 표시됩니다. 그런 다음 Fingerbot을 다시 사용해 보세요.

6. 문제가 지속되면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 문의하고 추가 문제 해결을 위해 아래 정보를 제공하십시오.

    - 다음 명령의 출력:

        ```
        fingerbot action
        ```
        ```
        ls -l /
        ```

    - **Help** > **Export Log Files**에서 내보낸 최신 KVM 로그입니다.

        ![export logs](https://static.gl-inet.com/docs/kvm/faq/fingerbot_fails_to_press/export_logs.png){class="glboxshadow"}

---

아직도 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

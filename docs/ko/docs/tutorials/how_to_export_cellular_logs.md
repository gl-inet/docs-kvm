# 셀룰러 로그를 내보내는 방법 {#how-to-export-cellular-logs}

이 튜토리얼에서는 문제 해결을 위해 KVM 장치에서 셀룰러 관련 로그를 내보내는 방법을 설명합니다.

다음 단계에서는 Comet 5G (GL-RM10RC)를 예로 사용합니다.

1. KVM 콘솔에 로그인하고 **Virtual Media**로 이동하여 활성화되어 있는지 확인하세요.

2. **Toolbox** -> **Terminal**로 이동하세요. **Access**를 클릭하여 KVM 터미널에 접속하세요.

    ![access terminal](https://static.gl-inet.com/docs/kvm/tutorials/export_cellular_logs/access_terminal.png){class="glboxshadow"}

3. 터미널 창에서 다음 명령을 실행하여 QLog 프로그램을 시작하세요.

    ```
    QLog_1.5.22 -s /userdata/media/ -f /etc/HN_default.cfg & ubus call modem at '{"AT":"AT+QCFG=\"DBGCTL\",0"}'
    ```

    ![qlog 1](https://static.gl-inet.com/docs/kvm/tutorials/export_cellular_logs/qlog1.jpg){class="glboxshadow"}

    아래와 같이 QLog 초기화 정보에 이어 수신 데이터량, 경과 시간 등의 실시간 통계가 표시됩니다.

    ![qlog 2](https://static.gl-inet.com/docs/kvm/tutorials/export_cellular_logs/qlog2.jpg){class="glboxshadow"}

4. Enter 키를 누르고 다음 명령을 순서대로 실행하여 모뎀을 다시 시작하세요. 이렇게 하면 장치가 전체 시작 과정의 로그를 수집할 수 있습니다.

    ```
    ubus call modem at '{"AT":"AT+CFUN=0"}'
    ```

    ```
    ubus call modem at '{"AT":"AT+CFUN=1"}'
    ```

    ![qlog 3](https://static.gl-inet.com/docs/kvm/tutorials/export_cellular_logs/qlog3.png){class="glboxshadow"}

5. 충분한 로그 데이터를 수집할 수 있도록 3-5분 동안 기다리세요. 이후 다음 명령을 입력하여 QLog 프로세스를 중지하세요.

    ```
    ps | grep QLog | grep -v grep | awk '{print $1}' | xargs kill -9
    ```

    ![qlog 4](https://static.gl-inet.com/docs/kvm/tutorials/export_cellular_logs/qlog4.png){class="glboxshadow"}

6. 로그를 내보내세요.

    셀룰러 모뎀 로그는 **/userdata/media/** 디렉터리에 `xxx.qmdl` 접미사가 붙은 파일로 저장됩니다.

    KVM 콘솔에 로그인하고 **Virtual Media**로 이동하여 접미사가 `xxx.qmdl`인 대상 파일을 찾으세요. 해당 파일을 다운로드하여 GL.iNet 기술 지원팀에 전달하세요.

    ![qlog 5](https://static.gl-inet.com/docs/kvm/tutorials/export_cellular_logs/qlog5.png){class="glboxshadow"}

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

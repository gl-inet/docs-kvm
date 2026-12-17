# KVM에서 보내는 PING/ICMP 패킷을 비활성화하는 방법 {#how-to-disable-outgoing-pingicmp-packets-from-kvm}

KVM 장치는 네트워크 연결 상태를 감지하기 위해 주기적으로 PING(ICMP) 패킷을 보냅니다. 이 문서에서는 이 동작을 비활성화하는 방법과 그에 따른 부작용을 설명합니다.

## 이더넷 전용 장치 {#for-ethernet-only-devices}

Comet (GL-RM1), Comet PoE (GL-RM1PE)와 같이 이더넷 연결만 지원하는 장치는 인터넷 연결을 확인하기 위해 기본 게이트웨이로 PING 패킷을 보냅니다. 결과는 LED 상태로 표시됩니다.

이 동작을 일시적으로 비활성화하려면 다음 명령을 실행하세요:

```bash
/etc/init.d/S23led stop
```

> **참고:** 이 서비스를 비활성화하면 **Reset 버튼**도 사용할 수 없게 됩니다.

## 이더넷과 Wi-Fi를 모두 지원하는 장치 {#for-devices-with-both-ethernet-and-wi-fi}

이더넷과 Wi-Fi를 모두 지원하는 장치는 각 네트워크 인터페이스의 인터넷 연결을 확인하기 위해 공용 DNS 서버로 PING 패킷을 보냅니다. 이 메커니즘은 동적 다중 WAN 장애 조치에 사용되며, 이더넷 연결에서 인터넷 액세스가 끊기면 장치가 Wi-Fi로 전환할 수 있도록 합니다.

이 동작을 일시적으로 비활성화하려면 다음 명령을 실행하세요:

```bash
/etc/init.d/S98multi-wan stop
```

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

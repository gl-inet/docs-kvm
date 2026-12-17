# USB TTL을 통해 시리얼 콘솔에 액세스하는 방법 {#how-to-access-serial-console-via-usb-ttl}

USB TTL 어댑터로 시리얼 디버깅을 수행하려면 다음 단계를 따르세요:

1. USB TTL 어댑터를 KVM 장치의 USB 포트에 연결하세요.
2. 다음 명령을 실행하여 시리얼 포트에 연결하세요:

```bash
minicom -D /dev/ttyUSB0 -b 115200
```

이 명령은 `/dev/ttyUSB0`에 전송 속도 `115200`으로 시리얼 연결을 설정합니다.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

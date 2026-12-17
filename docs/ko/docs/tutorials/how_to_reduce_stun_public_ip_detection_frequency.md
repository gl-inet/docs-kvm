# STUN 공인 IP 감지 빈도를 줄이는 방법 {#how-to-reduce-stun-public-ip-detection-frequency}

KVM 장치는 원격 액세스를 위해 STUN 요청으로 공인 IP 주소를 감지합니다. 기본적으로 일정한 간격으로 STUN 감지 요청을 보냅니다. 로컬 네트워크나 VPN을 통해서만 KVM에 액세스하는 경우 설정을 조정하여 STUN 요청 빈도를 줄일 수 있습니다.

SSH를 통해 KVM에 로그인하거나 KVM 콘솔에서 **Toolbox** > **Terminal**을 여세요. 기존 재정의 파일을 수정하기 전에 백업하세요:

```bash
cp -p /etc/kvmd/override.yaml /etc/kvmd/override.yaml.bak
vi /etc/kvmd/override.yaml
```

`override.yaml.bak` 백업이 이미 있다면 기존 백업을 보존하도록 다른 백업 파일 이름을 사용하세요. `override.yaml`이 없으면 백업 명령을 건너뛰고 편집기로 파일을 생성하세요.

기존의 모든 재정의 설정을 유지하면서 다음 설정을 파일에 병합하세요:

```yaml
janus:
    check:
        retries: 10000
```

`janus` 섹션이 이미 있다면 해당 섹션 안에 `check.retries`를 추가하거나 값을 변경하세요. `janus` 아래에 `check`가 이미 있다면 그 안의 `retries` 값을 변경하거나 추가하세요. `janus` 또는 `check` 키를 중복으로 만들지 마세요. YAML 들여쓰기에는 공백을 사용하고 완료되면 파일을 저장하세요.

> **참고:** 이 설정은 Janus에서 보내는 STUN 요청 수를 크게 줄입니다. 다만 외부 네트워크 연결을 위한 STUN 홀 펀칭의 성공률도 낮아질 수 있습니다. **로컬 네트워크나 VPN을 통해서만 KVM에 액세스하는 경우에만 적용하세요.**

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

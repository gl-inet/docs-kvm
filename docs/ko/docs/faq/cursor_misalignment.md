# 로컬 커서와 원격 커서가 일치하지 않을 때 해결 방법 {#what-should-i-do-if-the-local-and-remote-cursors-dont-match}

제어 장치의 로컬 커서가 제어 대상 장치의 원격 커서와 일치하지 않으면 아래 문제 해결 단계를 따르세요.

![cursor misalignment](https://static.gl-inet.com/docs/kvm/faq/cursor_misalignment/mouse_cursor.png){class="glboxshadow"}

1. 마우스를 움직이지 않을 때는 두 커서가 일치하지만 움직이면 어긋나는 경우 양쪽 장치의 네트워크를 확인하여 연결이 안정적인지 확인하세요.

    또한 제어 화면에 원격 커서만 표시되도록 로컬 커서를 숨겨 커서 정렬 문제를 방지할 수 있습니다.

    KVM 콘솔에서 **Session** -> **Mouse**(Comet Q에서는 **Settings** -> **Audio&Keyboard&Mouse**)로 이동하여 **Show Local Cursor**를 비활성화하세요.

    ![hide local cursor](https://static.gl-inet.com/docs/kvm/faq/cursor_misalignment/hide_local_cursor.png){class="glboxshadow"}

2. 마우스를 움직이지 않을 때도 두 커서가 일치하지 않고 KVM이 Comet Q (GL-RMQ1)인 경우 KVM 콘솔에서 장치 유형을 다시 선택하세요. 문제가 지속되면 다음 단계로 진행하세요.

    ![device type](https://static.gl-inet.com/docs/kvm/faq/cursor_misalignment/device_type.png){class="glboxshadow"}

3. 제어 대상 장치가 노트북인 경우 잘못된 디스플레이 해상도가 원인일 가능성이 높습니다.

    노트북의 화면 종횡비를 확인한 다음 제어 대상 노트북의 해상도를 조정하거나 KVM 장치의 EDID 설정을 수정할 수 있습니다.

    ??? note "제어 대상 노트북의 해상도 조정"

        **macOS의 경우**:

        1. **Settings** -> **Displays** -> **Optimize for**로 이동하세요.

            ![mac displays](https://static.gl-inet.com/docs/kvm/faq/cursor_misalignment/macos1.png){class="glboxshadow" width="582"}

        2. **GLKVM**으로 변경하세요.

            ![select glkvm](https://static.gl-inet.com/docs/kvm/faq/cursor_misalignment/macos2.png){class="glboxshadow" width="582"}

        3. 해당 해상도를 선택한 다음 두 마우스 커서가 겹치는지 확인하세요.

            ![resolution](https://static.gl-inet.com/docs/kvm/faq/cursor_misalignment/macos3.png){class="glboxshadow"}

        **Windows의 경우**:

        1. **Settings** -> **System** -> **Displays**로 이동하세요.

            ![windows display](https://static.gl-inet.com/docs/kvm/faq/cursor_misalignment/windows1.png){class="glboxshadow"}

        2. 아래로 스크롤하여 **Display resolution**을 찾아 오른쪽에 있는 상자를 클릭하세요.

            ![display resolution](https://static.gl-inet.com/docs/kvm/faq/cursor_misalignment/windows2.png){class="glboxshadow"}

        3. 적절한 디스플레이 해상도를 선택한 후 팝업 창에서 **Keep changes**를 클릭하여 적용하세요.

            ![display resolution](https://static.gl-inet.com/docs/kvm/faq/cursor_misalignment/windows3.png){class="glboxshadow"}

            ![display resolution](https://static.gl-inet.com/docs/kvm/faq/cursor_misalignment/windows4.png){class="glboxshadow"}

    ??? note "KVM 장치의 EDID 설정 수정"

        Extended Display Identification Data(확장 디스플레이 식별 데이터)의 약어인 EDID는 최적의 디스플레이 매개변수를 자동으로 일치시킵니다. 기본 EDID는 대부분의 시나리오에 적합하며 일반적으로 수정할 필요가 없습니다. [GL.iNet KVM의 EDID 설정 방법](../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}을 참조하세요.

        EDID를 변경했지만 화면이 업데이트되지 않으면 제어 대상 장치를 다시 시작해 보세요.

4. 제어 대상 장치가 노트북이 아닌 경우(예: 외부 모니터가 연결된 데스크톱 PC), 기본 디스플레이의 화면 비율을 확인한 다음 이에 맞게 KVM의 EDID를 변경하세요. [GL.iNet KVM의 EDID 설정 방법](../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}을 참조하세요.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.

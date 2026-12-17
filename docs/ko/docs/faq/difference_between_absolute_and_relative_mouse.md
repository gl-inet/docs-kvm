# 절대 마우스와 상대 마우스의 차이점은 무엇입니까 {#what-is-the-difference-between-absolute-mouse-and-relative-mouse}

GL.iNet KVM의 경우 콘솔의 **Mouse Mode**는 **Absolute** 및 **Relative**의 두 가지 옵션을 제공합니다. 이 두 가지 모드는 마우스 제어 동작, 적용 가능한 시나리오 및 사용자 경험이 크게 다르며, 실제 요구 사항에 따라 적절한 모드를 선택하는 데 도움이 되도록 다음과 같이 자세히 설명합니다.

![mouse mode](https://static.gl-inet.com/docs/kvm/faq/difference_between_absolute_and_relative_mouse/mouse_mode.png){class="glboxshadow"}

## 절대 마우스 {#absolute-mouse}

절대 모드는 로컬 컴퓨터와 대상 장치 간에 원활하고 동기화된 마우스 제어를 달성하도록 설계되었습니다. 이 모드가 활성화되면 로컬 컴퓨터와 대상 장치의 마우스 커서가 동일한 좌표계에 매핑됩니다. KVM 콘솔과 원격 화면에서 로컬 마우스 커서를 부드럽고 원활하게 이동할 수 있습니다. 원격 커서는 로컬 커서의 움직임을 실시간으로 따라갑니다.

사용 중에 약간의 지연이 발생할 수 있으며 이는 네트워크 전송 및 비디오 인코딩으로 인해 발생하는 정상적인 현상입니다. 이 지연으로 인해 원격 커서가 로컬 커서보다 약간 느려지지만 전반적인 작동 부드러움에는 영향을 미치지 않습니다.

![absolute](https://static.gl-inet.com/docs/kvm/faq/difference_between_absolute_and_relative_mouse/absolute.gif)

## 상대 마우스 {#relative-mouse}

절대 모드와 달리 상대 모드에서는 로컬 커서와 원격 커서가 별도의 레이어에서 작동하며 좌표가 동기화되지 않습니다. 대상 장치를 제어하려면 먼저 원격 창 내부를 클릭하여 커서 포커스를 확보해야 합니다.

이 모드에 있는 동안 원격 커서는 원격 창에 "제한"되어 경계를 넘어 로컬 데스크탑으로 유연하게 이동할 수 없습니다. 원격 창의 가장자리는 장벽 역할을 하여 제어된 환경 내에서 커서를 가둡니다. 커서를 놓고 로컬 컴퓨터에 대한 제어권을 다시 얻으려면 `Esc` 키를 누르기만 하면 됩니다.

![relative](https://static.gl-inet.com/docs/kvm/faq/difference_between_absolute_and_relative_mouse/relative.gif)

상대 모드에서는 0.1에서 2.0 범위의 **Relative Sensitivity**를 조정할 수 있습니다.

![relative sensitivity](https://static.gl-inet.com/docs/kvm/faq/difference_between_absolute_and_relative_mouse/relative_sensitivity.png){class="glboxshadow"}

## 주요 차이점 {#key-differences}

| 특징 | 절대 마우스 | 상대 마우스 |
| -------------------- | ------------------------------ | -----------------------------  |
| 커서 조정 | 로컬 및 원격 커서가 동기화됩니다(동일한 좌표계) | 로컬 및 원격 커서가 별도의 레이어에 있음(좌표 동기화 없음) |
| 제어 방식 | 클릭하여 포커스를 확보할 필요 없이 화면 간을 원활하게 이동 | 원격 화면을 클릭하여 포커스를 확보해야 하며 화면 간을 원활하게 이동할 수 없음 |
| 지연 | 약간의 지연(네트워크/비디오 인코딩) | 지연이 거의 없음(동작 증분만 전송) |
| 적용 가능한 시나리오 | 원활한 다중 화면 제어, 잦은 화면 전환, 정확한 위치 지정(원격 사무, 그래픽 디자인) | 절대 마우스 모드를 지원하지 않는 구형 장치/BIOS/UEFI, 실수로 클릭하는 상황 방지, 불안정한 네트워크(낮은 지연 시간) |

## 요약 {#summary}

Absolute Mouse는 원활하고 통합된 제어 경험을 우선시하는 반면, Relative Mouse는 호환성과 안정성에 중점을 둡니다.

GL.iNet KVM의 대부분의 일일 원격 제어 시나리오에서는 절대 모드가 권장되는 기본 옵션입니다. 호환성 문제가 있거나 특별한 작업이 필요한 경우 상대 모드를 선택할 수 있습니다.

- 원활한 일일 원격 제어를 위해 **Absolute Mouse**를 사용하십시오.
- BIOS 액세스, 절대 위치 지정을 지원하지 않는 이전 장치 또는 실수로 클릭하는 것을 방지하려면 **Relative Mouse**를 사용하십시오.

---

아직도 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.

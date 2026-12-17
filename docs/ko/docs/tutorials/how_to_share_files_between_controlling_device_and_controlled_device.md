# 제어 장치와 제어 대상 장치 간에 파일을 공유하는 방법 {#how-to-share-files-between-controlling-and-controlled-devices}

GL.iNet KVM은 읽기/쓰기가 가능한 USB 드라이브를 에뮬레이트하여 제어 장치와 제어 대상 장치 간에 파일을 공유하고 관리할 수 있습니다.

다음 단계에서는 Comet (GL-RM1)을 예로 사용합니다.

## 제어 대상 장치로 파일 보내기 {#send-files-to-controlled-device}

제어 장치에서 제어 대상 장치로 파일을 공유하려면 다음 단계를 따르세요.

1. 콘솔에서 **Virtual Media**로 이동하세요. 제어 장치에서 파일을 상자로 끌어 놓거나 상자를 클릭하여 업로드하세요. URL에서 업로드할 수도 있습니다.

    업로드가 완료되면 파일이 다음과 같이 표시됩니다.

    ![upload files](https://static.gl-inet.com/docs/kvm/tutorials/share_files_via_virtual_media/file-sharing1.png){class="glboxshadow"}

2. **Mount To Remote** -> **File Sharing**을 클릭하세요.

    ![file sharing](https://static.gl-inet.com/docs/kvm/tutorials/share_files_via_virtual_media/file-sharing2.png){class="glboxshadow"}

3. 아래와 같이 콘솔에 파일 공유 단계가 표시된 창이 나타납니다.

    ![file sharing tips](https://static.gl-inet.com/docs/kvm/tutorials/share_files_via_virtual_media/file-sharing3.png){class="glboxshadow"}

4. 잠시 기다리면 **"GLKVM"**이라는 드라이브가 화면에 자동으로 나타납니다. 이제 Comet은 제어 대상 장치에서 읽기/쓰기가 가능한 USB 드라이브를 에뮬레이트하며, 이전에 업로드한 파일이 제어 대상 장치에 공유됩니다.

    이제 제어 대상 장치에서 이 드라이브의 파일을 확인하거나 이동하거나 삭제할 수 있습니다.

    ![file shared](https://static.gl-inet.com/docs/kvm/tutorials/share_files_via_virtual_media/file-sharing4.png){class="glboxshadow"}

    **팁**: 드라이브가 자동으로 나타나지 않으면 제어 대상 장치의 **This PC**로 이동하세요.

    ![this pc](https://static.gl-inet.com/docs/kvm/tutorials/share_files_via_virtual_media/thispc.png){class="glboxshadow"}

    **"GLKVM"**이라는 드라이브를 찾으세요. 이제 이 드라이브의 파일을 확인하거나 이동하거나 삭제할 수 있습니다.

5. 공유를 중지하려면 도구 모음에서 **Virtual Media**를 클릭한 다음 **Stop Sharing**을 클릭하세요.

    ![stop sharing](https://static.gl-inet.com/docs/kvm/tutorials/share_files_via_virtual_media/stop-sharing1.png){class="glboxshadow"}

## 제어 대상 장치에서 파일 가져오기 {#get-files-from-controlled-device}

제어 대상 장치에서 파일을 받으려면 다음 단계를 따르세요.

1. 제어 대상 장치에서 공유할 파일을 **GLKVM** 드라이브로 이동하거나 복사하세요.

    아래와 같이 제어 대상 장치의 바탕 화면에서 파일 하나를 **GLKVM** 디스크로 이동했습니다.

    ![copy file to disk](https://static.gl-inet.com/docs/kvm/tutorials/share_files_via_virtual_media/file-sharing5.png){class="glboxshadow"}

2. Comet 콘솔로 돌아가 도구 모음에서 **Virtual Media**를 클릭한 다음 **Stop Sharing**을 클릭하세요.

    ![stop sharing](https://static.gl-inet.com/docs/kvm/tutorials/share_files_via_virtual_media/stop-sharing2.png){class="glboxshadow"}

3. 그러면 이 파일이 아래와 같이 **Virtual Media**에 표시됩니다. 이제 Comet에서 제어 장치로 이 파일을 다운로드할 수 있습니다.

    ![file shared](https://static.gl-inet.com/docs/kvm/tutorials/share_files_via_virtual_media/file-sharing6.png){class="glboxshadow"}

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
